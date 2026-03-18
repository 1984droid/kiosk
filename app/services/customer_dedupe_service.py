"""
Customer Deduplication Service

Identifies and merges duplicate customer records using ML-based scoring.
Preserves the core business logic from the original CustomerDeduplicater system.
"""
from __future__ import annotations

import re
import uuid
from datetime import datetime
from typing import List, Dict, Set, Tuple, Optional, Any
from collections import defaultdict

try:
    import Levenshtein
    HAS_LEVENSHTEIN = True
except ImportError:
    HAS_LEVENSHTEIN = False

from app.infrastructure.excede_client import ExcedeGateway
from app.schemas.customer_dedupe import (
    NormalizedCustomer,
    MatchFeatures,
    CustomerPair,
    DuplicateCluster,
    DedupeAnalysisRequest,
    DedupeAnalysisResponse,
    DedupeDecision,
    BlockingStrategy,
    MergePreview,
    ClusterListResponse,
    DedupeStatistics,
)

from excede_sdk.excede_api_client.models.db_search_criteria import DbSearchCriteria
from excede_sdk.excede_api_client.models.cocus import COCUS
from excede_sdk.excede_api_client.models.cocus_db_search_result import COCUSDbSearchResult
from excede_sdk.excede_api_client.models.cocuscon_db_search_result import COCUSCONDbSearchResult
from excede_sdk.excede_api_client.models.cocuscon import COCUSCON
from excede_sdk.excede_api_client.types import UNSET, Unset


class CustomerDedupeService:
    """
    Service for customer deduplication operations.

    This service implements the core deduplication logic:
    1. Fetch and normalize customer records
    2. Generate candidate pairs using blocking strategies
    3. Score pairs using weighted features
    4. Build clusters of duplicates
    5. Preview and execute merges
    """

    # Feature weights (calibrated from original system)
    FEATURE_WEIGHTS = {
        "phone_exact_any": 3.50,
        "email_exact_any": 3.20,
        "org_domain_exact": 2.40,
        "name_similarity": 1.80,  # Multiplied by similarity score
        "address_full_exact": 2.00,
        "house_zip_both": 2.20,
        "channels_agree_2plus": 1.00,
        "all_channels_differ": -1.80,  # Penalty
        "contact_email_match": 0.80,
        "contact_phone_match": 0.80,
    }

    def __init__(self, gateway: ExcedeGateway):
        self.gateway = gateway
        self._cache: Dict[str, Any] = {}  # Simple in-memory cache
        self._clusters: Dict[str, DuplicateCluster] = {}  # Cluster storage

    # ==================== Public API ====================

    def run_analysis(self, request: DedupeAnalysisRequest) -> DedupeAnalysisResponse:
        """
        Run full deduplication analysis.

        Returns analysis summary with cluster count and statistics.
        """
        run_id = f"dedupe_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"

        # 1. Fetch and normalize customers
        customers = self._fetch_and_normalize_customers(
            branch_ids=request.branch_ids,
            use_cached=request.use_cached
        )

        # 2. Generate candidate pairs using blocking
        pairs = self._generate_candidate_pairs(
            customers=customers,
            strategies=request.blocking_strategies
        )

        # 3. Score pairs
        scored_pairs = self._score_pairs(
            pairs=pairs,
            customers={c.id: c for c in customers},
            min_score=request.min_score
        )

        # 4. Build clusters
        clusters = self._build_clusters(
            scored_pairs=scored_pairs,
            customers={c.id: c for c in customers},
            auto_merge_threshold=request.auto_merge_threshold
        )

        # Store clusters for later retrieval
        for cluster in clusters:
            self._clusters[cluster.id] = cluster

        # 5. Generate statistics
        auto_merge_count = sum(1 for c in clusters if c.max_score >= request.auto_merge_threshold)

        statistics = {
            "run_id": run_id,
            "analysis_date": datetime.utcnow().isoformat(),
            "blocking_strategies_used": [s.value for s in request.blocking_strategies],
            "score_thresholds": {
                "min_review": request.min_score,
                "auto_merge": request.auto_merge_threshold,
            },
            "branch_ids_analyzed": request.branch_ids or ["all"],
        }

        return DedupeAnalysisResponse(
            run_id=run_id,
            customers_analyzed=len(customers),
            pairs_generated=len(scored_pairs),
            clusters_found=len(clusters),
            auto_merge_count=auto_merge_count,
            review_required_count=len(clusters) - auto_merge_count,
            statistics=statistics,
            cache_used=request.use_cached and "customers" in self._cache,
        )

    def get_clusters(
        self,
        decision_filter: Optional[DedupeDecision] = None,
        min_score: Optional[float] = None,
        branch_ids: Optional[List[str]] = None,
    ) -> ClusterListResponse:
        """Get list of clusters with optional filtering."""
        clusters = list(self._clusters.values())

        # Apply filters
        if decision_filter:
            clusters = [c for c in clusters if c.decision == decision_filter]

        if min_score is not None:
            clusters = [c for c in clusters if c.max_score >= min_score]

        if branch_ids:
            clusters = [
                c for c in clusters
                if any(cust.branch_id in branch_ids for cust in c.customers)
            ]

        # Sort by score descending
        clusters.sort(key=lambda c: c.max_score, reverse=True)

        return ClusterListResponse(
            total_clusters=len(clusters),
            clusters=clusters,
            decision_filter=decision_filter,
            min_score_filter=min_score,
            branch_filter=branch_ids,
        )

    def get_cluster_by_id(self, cluster_id: str) -> Optional[DuplicateCluster]:
        """Get a specific cluster by ID."""
        return self._clusters.get(cluster_id)

    def update_cluster_decision(
        self,
        cluster_id: str,
        decision: DedupeDecision,
        canonical_id: Optional[str] = None,
        notes: Optional[str] = None,
        decided_by: str = "api_user",
    ) -> DuplicateCluster:
        """Update cluster decision (approve/reject/skip)."""
        cluster = self._clusters.get(cluster_id)
        if not cluster:
            raise ValueError(f"Cluster {cluster_id} not found")

        # Update canonical if specified
        if canonical_id and canonical_id in cluster.customer_ids:
            cluster.canonical_id = canonical_id

        cluster.decision = decision
        cluster.decided_by = decided_by
        cluster.decided_at = datetime.utcnow()
        cluster.notes = notes

        return cluster

    def preview_merge(self, cluster_id: str) -> MergePreview:
        """
        Preview merge operation without executing.

        Shows what changes would be made to canonical customer,
        what contacts would be created, vehicles transferred, etc.
        """
        cluster = self._clusters.get(cluster_id)
        if not cluster:
            raise ValueError(f"Cluster {cluster_id} not found")

        canonical = next((c for c in cluster.customers if c.id == cluster.canonical_id), None)
        if not canonical:
            raise ValueError(f"Canonical customer {cluster.canonical_id} not found")

        duplicates = [c for c in cluster.customers if c.id != cluster.canonical_id]

        # Determine canonical updates (fill empty fields)
        canonical_updates = self._compute_canonical_updates(canonical, duplicates)

        # Contacts to create from duplicate data
        contacts_to_create = self._compute_contacts_to_create(canonical, duplicates)

        # Placeholder for vehicle transfer (requires API call)
        vehicles_to_transfer = []

        # Customers to deactivate
        customers_to_deactivate = [d.id for d in duplicates]

        # Estimate API calls
        api_calls = (
            1  # Update canonical
            + len(contacts_to_create)  # Create contacts
            + len(vehicles_to_transfer)  # Transfer vehicles
            + len(customers_to_deactivate)  # Deactivate
        )

        return MergePreview(
            cluster_id=cluster_id,
            canonical_id=cluster.canonical_id,
            duplicate_ids=[d.id for d in duplicates],
            canonical_updates=canonical_updates,
            contacts_to_create=contacts_to_create,
            vehicles_to_transfer=vehicles_to_transfer,
            customers_to_deactivate=customers_to_deactivate,
            estimated_api_calls=api_calls,
        )

    def delete_cluster(self, cluster_id: str) -> bool:
        """Delete a cluster from storage."""
        if cluster_id in self._clusters:
            del self._clusters[cluster_id]
            return True
        return False

    def get_statistics(self) -> DedupeStatistics:
        """Get overall deduplication statistics."""
        clusters = list(self._clusters.values())

        # Count by decision
        decision_counts = defaultdict(int)
        for c in clusters:
            decision_counts[c.decision.value] += 1

        # Count by score range
        auto_merge = sum(1 for c in clusters if c.max_score >= 0.99)
        high_conf = sum(1 for c in clusters if 0.95 <= c.max_score < 0.99)
        medium_conf = sum(1 for c in clusters if 0.90 <= c.max_score < 0.95)
        low_conf = sum(1 for c in clusters if c.max_score < 0.90)

        # Get unique customers and pairs
        all_customer_ids = set()
        total_pairs = 0
        for c in clusters:
            all_customer_ids.update(c.customer_ids)
            total_pairs += len(c.pairs)

        return DedupeStatistics(
            total_customers=len(all_customer_ids),
            total_pairs=total_pairs,
            total_clusters=len(clusters),
            pending_count=decision_counts["pending"],
            approved_count=decision_counts["approved"],
            rejected_count=decision_counts["rejected"],
            skipped_count=decision_counts["skipped"],
            auto_merge_eligible=auto_merge,
            high_confidence=high_conf,
            medium_confidence=medium_conf,
            low_confidence=low_conf,
            last_analysis_run=datetime.utcnow() if clusters else None,
            last_merge_execution=None,  # TODO: Track this
        )

    # ==================== Private Methods ====================

    def _fetch_and_normalize_customers(
        self,
        branch_ids: Optional[List[str]] = None,
        use_cached: bool = True,
    ) -> List[NormalizedCustomer]:
        """Fetch customers from API and normalize for matching."""
        # Check cache first
        cache_key = f"customers_{','.join(branch_ids or ['all'])}"
        if use_cached and cache_key in self._cache:
            return self._cache[cache_key]

        # Build search criteria
        criteria = DbSearchCriteria(
            where="inactive = 0",  # Only active customers
            order_by="id",
            limit=10000,  # Fetch up to 10,000 customers
        )

        # Fetch customers from API
        result = self.gateway._client.dispatch(
            "excede_sdk.excede_api_client.api.customer.post_api_search_customer",
            body=criteria,
        )

        # Parse results
        if isinstance(result, COCUSDbSearchResult):
            raw_customers = result.items or []
        elif isinstance(result, dict):
            raw_customers = result.get("items", [])
            if raw_customers and isinstance(raw_customers[0], dict):
                raw_customers = [COCUS.from_dict(c) for c in raw_customers]
        else:
            raw_customers = []

        # Fetch customer contacts to enrich records
        contact_map = self._fetch_customer_contacts()

        # Normalize and enrich customers with contact data
        customers = []
        for c in raw_customers:
            normalized = self._normalize_customer(c)
            # Enrich with contact emails/phones
            cus_id = normalized.id
            if cus_id in contact_map:
                for contact in contact_map[cus_id]:
                    # Add contact emails
                    for email in [contact.get('email_home'), contact.get('email_work'), contact.get('email_other')]:
                        if email and '@' in str(email):
                            email_lower = str(email).lower().strip()
                            if email_lower not in normalized.emails:
                                normalized.emails.append(email_lower)
                    # Add contact phones
                    for phone in [contact.get('phone_home'), contact.get('phone_work'), contact.get('phone_other')]:
                        if phone:
                            phone_str = str(phone).strip()
                            if phone_str and phone_str not in normalized.phones:
                                normalized.phones.append(phone_str)
            customers.append(normalized)

        # Filter by branch if specified
        if branch_ids:
            customers = [c for c in customers if c.branch_id in branch_ids]

        # Cache result
        self._cache[cache_key] = customers

        return customers

    def _fetch_customer_contacts(self) -> Dict[str, List[Dict[str, Any]]]:
        """Fetch all customer contacts (COCUSCON) and index by customer ID."""
        criteria = DbSearchCriteria(
            where="1=1",  # Fetch all
            limit=50000,  # Large limit for contacts
        )

        result = self.gateway._client.dispatch(
            "excede_sdk.excede_api_client.api.customer_contact.post_api_search_customer_contact",
            body=criteria,
        )

        # Parse results
        if isinstance(result, COCUSCONDbSearchResult):
            raw_contacts = result.items or []
        elif isinstance(result, dict):
            raw_contacts = result.get("items", [])
        else:
            raw_contacts = []

        # Index by customer ID
        contact_map: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        for contact in raw_contacts:
            if isinstance(contact, COCUSCON):
                cus_id = str(contact.cus_id) if hasattr(contact, 'cus_id') and contact.cus_id and not isinstance(contact.cus_id, Unset) else None
                if cus_id:
                    contact_map[cus_id].append({
                        'email_home': contact.email_home if hasattr(contact, 'email_home') and not isinstance(contact.email_home, Unset) else None,
                        'email_work': contact.email_work if hasattr(contact, 'email_work') and not isinstance(contact.email_work, Unset) else None,
                        'email_other': contact.email_other if hasattr(contact, 'email_other') and not isinstance(contact.email_other, Unset) else None,
                        'phone_home': contact.phone_home if hasattr(contact, 'phone_home') and not isinstance(contact.phone_home, Unset) else None,
                        'phone_work': contact.phone_work if hasattr(contact, 'phone_work') and not isinstance(contact.phone_work, Unset) else None,
                        'phone_other': contact.phone_other if hasattr(contact, 'phone_other') and not isinstance(contact.phone_other, Unset) else None,
                    })

        return dict(contact_map)

    def _normalize_customer(self, cocus: COCUS) -> NormalizedCustomer:
        """Convert COCUS API model to NormalizedCustomer."""
        # Helper to convert UNSET/None to proper value
        def coerce(val, default=""):
            if val is None or isinstance(val, Unset) or val is UNSET:
                return default
            return str(val).strip()

        # Extract emails
        emails = []
        for email_field in [cocus.email_home, cocus.email_work, cocus.email_other]:
            email = coerce(email_field)
            if email and "@" in email:
                emails.append(email.lower())

        # Extract phones
        phones = []
        for phone_field in [cocus.phone_home, cocus.phone_work, cocus.phone_other]:
            phone = coerce(phone_field)
            if phone:
                phones.append(phone)

        # Normalize company name
        name_raw = coerce(cocus.name)
        name_norm = self._normalize_company_name(name_raw) if name_raw else None

        return NormalizedCustomer(
            id=coerce(cocus.id),
            name_raw=name_raw or None,
            name_norm=name_norm,
            emails=emails,
            phones=phones,
            addr1=coerce(cocus.addr_1) or None,
            addr2=coerce(cocus.addr_2) or None,
            city=coerce(cocus.city) or None,
            state=coerce(cocus.state) or None,
            zip=coerce(cocus.post) or None,
            bill_addr1=coerce(cocus.bill_addr_1) or None,
            bill_city=coerce(cocus.bill_city) or None,
            bill_state=coerce(cocus.bill_state) or None,
            bill_zip=coerce(cocus.bill_post) or None,
            branch_id=coerce(cocus.id)[:3] if coerce(cocus.id) else None,  # First 3 chars of ID = branch
            active=not (cocus.inactive if hasattr(cocus, 'inactive') and cocus.inactive else False),
            date_created=cocus.date_create if hasattr(cocus, 'date_create') and not isinstance(cocus.date_create, Unset) else None,
            date_modified=cocus.date_update if hasattr(cocus, 'date_update') and not isinstance(cocus.date_update, Unset) else None,
        )

    def _normalize_company_name(self, name: str) -> str:
        """Normalize company name for matching (lowercase, remove punctuation, etc.)."""
        if not name:
            return ""

        # Convert to lowercase
        normalized = name.lower().strip()

        # Remove common business suffixes
        suffixes = [
            r'\s+inc\.?$', r'\s+incorporated$', r'\s+llc\.?$', r'\s+ltd\.?$',
            r'\s+limited$', r'\s+corp\.?$', r'\s+corporation$', r'\s+co\.?$',
            r'\s+company$', r'\s+&\s+co\.?$',
        ]
        for suffix in suffixes:
            normalized = re.sub(suffix, '', normalized)

        # Remove punctuation (except spaces)
        normalized = re.sub(r'[^\w\s]', '', normalized)

        # Normalize whitespace
        normalized = re.sub(r'\s+', ' ', normalized).strip()

        return normalized

    def _generate_candidate_pairs(
        self,
        customers: List[NormalizedCustomer],
        strategies: List[BlockingStrategy],
    ) -> Set[Tuple[str, str]]:
        """
        Generate candidate pairs using blocking strategies.

        Blocking reduces O(n²) comparisons by only pairing records
        that share certain characteristics (email, phone, zip, etc.).
        """
        pairs: Set[Tuple[str, str]] = set()

        # Build lookup indexes for each blocking strategy
        if BlockingStrategy.EMAIL_EXACT in strategies:
            pairs.update(self._block_by_email_exact(customers))

        if BlockingStrategy.PHONE_EXACT in strategies:
            pairs.update(self._block_by_phone_exact(customers))

        if BlockingStrategy.ORG_DOMAIN in strategies:
            pairs.update(self._block_by_org_domain(customers))

        if BlockingStrategy.ZIP_HOUSE in strategies:
            pairs.update(self._block_by_zip_house(customers))

        if BlockingStrategy.NAMEKEY_ZIP in strategies:
            pairs.update(self._block_by_namekey_zip(customers))

        return pairs

    def _score_pairs(
        self,
        pairs: Set[Tuple[str, str]],
        customers: Dict[str, NormalizedCustomer],
        min_score: float,
    ) -> List[CustomerPair]:
        """Score each candidate pair using weighted features."""
        scored_pairs: List[CustomerPair] = []

        for id1, id2 in pairs:
            c1 = customers.get(id1)
            c2 = customers.get(id2)

            if not c1 or not c2:
                continue

            # Compute features
            features = self._compute_features(c1, c2)

            # Skip if below minimum score
            if features.total_score < min_score:
                continue

            pair = CustomerPair(
                id=f"{id1}:{id2}",
                customer_id_1=id1,
                customer_id_2=id2,
                customer_name_1=c1.name_raw or c1.name_norm or "",
                customer_name_2=c2.name_raw or c2.name_norm or "",
                score=features.total_score,
                features=features,
                auto_merge=features.total_score >= 0.99,
            )

            scored_pairs.append(pair)

        return scored_pairs

    def _compute_features(
        self,
        c1: NormalizedCustomer,
        c2: NormalizedCustomer,
    ) -> MatchFeatures:
        """Compute all matching features for a pair."""
        features = MatchFeatures()
        reasons: List[str] = []

        # Exact email match
        email_overlap = set(c1.emails) & set(c2.emails)
        if email_overlap:
            features.email_exact_any = True
            reasons.append(f"Email match: {', '.join(list(email_overlap)[:2])}")

        # Exact phone match
        phone_overlap = set(c1.phones) & set(c2.phones)
        if phone_overlap:
            features.phone_exact_any = True
            reasons.append(f"Phone match: {', '.join(list(phone_overlap)[:2])}")

        # Org domain match (email domain)
        domains1 = {e.split('@')[1] for e in c1.emails if '@' in e}
        domains2 = {e.split('@')[1] for e in c2.emails if '@' in e}
        domain_overlap = domains1 & domains2
        if domain_overlap:
            features.org_domain_exact = True
            reasons.append(f"Domain match: {', '.join(list(domain_overlap)[:2])}")

        # Name similarity (Damerau-Levenshtein)
        if c1.name_norm and c2.name_norm:
            features.name_similarity = self._compute_name_similarity(c1.name_norm, c2.name_norm)
            if features.name_similarity > 0.8:
                reasons.append(f"Name similar: {features.name_similarity:.2f}")

        # Address exact match
        addr1 = self._normalize_address_for_comparison(c1.addr1, c1.city, c1.state, c1.zip)
        addr2 = self._normalize_address_for_comparison(c2.addr1, c2.city, c2.state, c2.zip)
        if addr1 and addr2 and addr1 == addr2:
            features.address_full_exact = True
            reasons.append("Address match")

        # House + ZIP match
        house1, zip1 = self._extract_house_number(c1.addr1), c1.zip
        house2, zip2 = self._extract_house_number(c2.addr1), c2.zip
        if house1 and house2 and zip1 and zip2:
            if house1 == house2 and self._normalize_zip(zip1) == self._normalize_zip(zip2):
                features.house_zip_both = True
                reasons.append(f"House+ZIP: {house1}, {zip1[:5]}")

        # Multi-channel agreement
        channels_agree = sum([
            features.phone_exact_any,
            features.email_exact_any,
            features.org_domain_exact,
            features.address_full_exact,
        ])
        features.channels_agree_2plus = channels_agree >= 2
        features.all_channels_differ = channels_agree == 0

        if features.all_channels_differ:
            reasons.append("⚠️ No channel overlap")

        # Compute weighted total score
        score = 0.0
        if features.phone_exact_any:
            score += self.FEATURE_WEIGHTS["phone_exact_any"]
        if features.email_exact_any:
            score += self.FEATURE_WEIGHTS["email_exact_any"]
        if features.org_domain_exact:
            score += self.FEATURE_WEIGHTS["org_domain_exact"]
        if features.address_full_exact:
            score += self.FEATURE_WEIGHTS["address_full_exact"]
        if features.house_zip_both:
            score += self.FEATURE_WEIGHTS["house_zip_both"]
        if features.channels_agree_2plus:
            score += self.FEATURE_WEIGHTS["channels_agree_2plus"]
        if features.all_channels_differ:
            score += self.FEATURE_WEIGHTS["all_channels_differ"]

        # Add name similarity contribution
        score += features.name_similarity * self.FEATURE_WEIGHTS["name_similarity"]

        # Normalize to 0-1 range (max possible score ~= 15, min ~= -2)
        features.total_score = max(0.0, min(1.0, (score + 2) / 17))
        features.reasons = reasons

        return features

    def _build_clusters(
        self,
        scored_pairs: List[CustomerPair],
        customers: Dict[str, NormalizedCustomer],
        auto_merge_threshold: float,
    ) -> List[DuplicateCluster]:
        """
        Build connected components (clusters) from scored pairs.

        Uses union-find algorithm to group transitively connected customers.
        """
        # Union-find parent tracker
        parent: Dict[str, str] = {}

        def find(x: str) -> str:
            if x not in parent:
                parent[x] = x
            if parent[x] != x:
                parent[x] = find(parent[x])  # Path compression
            return parent[x]

        def union(x: str, y: str) -> None:
            px, py = find(x), find(y)
            if px != py:
                parent[px] = py

        # Build connected components
        for pair in scored_pairs:
            union(pair.customer_id_1, pair.customer_id_2)

        # Group by cluster
        cluster_groups: Dict[str, List[str]] = defaultdict(list)
        cluster_pairs: Dict[str, List[CustomerPair]] = defaultdict(list)

        for pair in scored_pairs:
            root = find(pair.customer_id_1)
            cluster_groups[root].append(pair.customer_id_1)
            cluster_groups[root].append(pair.customer_id_2)
            cluster_pairs[root].append(pair)

        # Create cluster objects
        clusters: List[DuplicateCluster] = []

        for root, cust_ids in cluster_groups.items():
            unique_ids = list(set(cust_ids))

            # Get customer records
            cluster_customers = [customers[cid] for cid in unique_ids if cid in customers]
            if not cluster_customers:
                continue

            # Choose canonical (oldest/first by ID)
            canonical = sorted(cluster_customers, key=lambda c: c.id)[0]

            # Get all pairs
            pairs = cluster_pairs[root]

            # Compute statistics
            max_score = max(p.score for p in pairs)
            avg_score = sum(p.score for p in pairs) / len(pairs)

            cluster = DuplicateCluster(
                id=f"cluster_{uuid.uuid4().hex[:12]}",
                customer_ids=unique_ids,
                canonical_id=canonical.id,
                customers=cluster_customers,
                pairs=pairs,
                max_score=max_score,
                avg_score=avg_score,
                decision=DedupeDecision.PENDING,
            )

            clusters.append(cluster)

        return clusters

    def _compute_canonical_updates(
        self,
        canonical: NormalizedCustomer,
        duplicates: List[NormalizedCustomer],
    ) -> Dict[str, Any]:
        """
        Determine what fields to update on canonical customer.

        Strategy: Only fill empty fields (preserve existing data).
        """
        updates: Dict[str, Any] = {}

        # Collect all values from duplicates for each field
        all_emails = [e for d in duplicates for e in d.emails]
        all_phones = [p for d in duplicates for p in d.phones]

        # Fill empty email
        if not canonical.emails and all_emails:
            updates["emails"] = list(set(all_emails))

        # Fill empty phone
        if not canonical.phones and all_phones:
            updates["phones"] = list(set(all_phones))

        # Fill empty address
        if not canonical.addr1:
            for dup in duplicates:
                if dup.addr1:
                    updates.update({
                        "addr1": dup.addr1,
                        "addr2": dup.addr2,
                        "city": dup.city,
                        "state": dup.state,
                        "zip": dup.zip,
                    })
                    break

        return updates

    def _compute_contacts_to_create(
        self,
        canonical: NormalizedCustomer,
        duplicates: List[NormalizedCustomer],
    ) -> List[Dict[str, Any]]:
        """
        Generate contacts from duplicate customer data.

        Preserves person connections by creating contact records.
        """
        contacts: List[Dict[str, Any]] = []

        for dup in duplicates:
            # Use duplicate company name as contact name
            contact_name = dup.name_raw or dup.name_norm or "Unknown Contact"

            # Get first email/phone if available
            email = dup.emails[0] if dup.emails else None
            phone = dup.phones[0] if dup.phones else None

            if not email and not phone:
                continue  # Skip if no contact info

            contact = {
                "CustomerId": canonical.id,
                "Name": contact_name,
                "Email": email,
                "Phone": phone,
            }

            contacts.append(contact)

        return contacts

    # ==================== Blocking Helpers ====================

    def _block_by_email_exact(self, customers: List[NormalizedCustomer]) -> Set[Tuple[str, str]]:
        """Generate pairs that share at least one email address."""
        email_to_ids: Dict[str, List[str]] = defaultdict(list)
        for c in customers:
            for email in c.emails:
                email_to_ids[email].append(c.id)

        pairs: Set[Tuple[str, str]] = set()
        for ids in email_to_ids.values():
            if len(ids) > 1:
                for i, id1 in enumerate(ids):
                    for id2 in ids[i+1:]:
                        pairs.add((id1, id2) if id1 < id2 else (id2, id1))

        return pairs

    def _block_by_phone_exact(self, customers: List[NormalizedCustomer]) -> Set[Tuple[str, str]]:
        """Generate pairs that share at least one phone number."""
        phone_to_ids: Dict[str, List[str]] = defaultdict(list)
        for c in customers:
            for phone in c.phones:
                norm_phone = self._normalize_phone(phone)
                if norm_phone:
                    phone_to_ids[norm_phone].append(c.id)

        pairs: Set[Tuple[str, str]] = set()
        for ids in phone_to_ids.values():
            if len(ids) > 1:
                for i, id1 in enumerate(ids):
                    for id2 in ids[i+1:]:
                        pairs.add((id1, id2) if id1 < id2 else (id2, id1))

        return pairs

    def _block_by_org_domain(self, customers: List[NormalizedCustomer]) -> Set[Tuple[str, str]]:
        """Generate pairs that share an email domain."""
        domain_to_ids: Dict[str, List[str]] = defaultdict(list)
        for c in customers:
            domains = {e.split('@')[1] for e in c.emails if '@' in e}
            for domain in domains:
                domain_to_ids[domain].append(c.id)

        pairs: Set[Tuple[str, str]] = set()
        for ids in domain_to_ids.values():
            if len(ids) > 1:
                for i, id1 in enumerate(ids):
                    for id2 in ids[i+1:]:
                        pairs.add((id1, id2) if id1 < id2 else (id2, id1))

        return pairs

    def _block_by_zip_house(self, customers: List[NormalizedCustomer]) -> Set[Tuple[str, str]]:
        """Generate pairs that share ZIP code + house number."""
        zip_house_to_ids: Dict[str, List[str]] = defaultdict(list)
        for c in customers:
            house = self._extract_house_number(c.addr1)
            zip_norm = self._normalize_zip(c.zip)
            if house and zip_norm:
                key = f"{zip_norm}:{house}"
                zip_house_to_ids[key].append(c.id)

        pairs: Set[Tuple[str, str]] = set()
        for ids in zip_house_to_ids.values():
            if len(ids) > 1:
                for i, id1 in enumerate(ids):
                    for id2 in ids[i+1:]:
                        pairs.add((id1, id2) if id1 < id2 else (id2, id1))

        return pairs

    def _block_by_namekey_zip(self, customers: List[NormalizedCustomer]) -> Set[Tuple[str, str]]:
        """Generate pairs that share name key (first 3 chars) + ZIP."""
        namekey_zip_to_ids: Dict[str, List[str]] = defaultdict(list)
        for c in customers:
            if not c.name_norm:
                continue
            name_key = c.name_norm[:3].lower()
            zip_norm = self._normalize_zip(c.zip)
            if name_key and zip_norm:
                key = f"{name_key}:{zip_norm}"
                namekey_zip_to_ids[key].append(c.id)

        pairs: Set[Tuple[str, str]] = set()
        for ids in namekey_zip_to_ids.values():
            if len(ids) > 1:
                for i, id1 in enumerate(ids):
                    for id2 in ids[i+1:]:
                        pairs.add((id1, id2) if id1 < id2 else (id2, id1))

        return pairs

    # ==================== Normalization Helpers ====================

    def _normalize_phone(self, phone: str) -> str:
        """Normalize phone to digits only."""
        if not phone:
            return ""
        digits = re.sub(r'\D', '', phone)
        # Strip leading 1 for US numbers
        if len(digits) == 11 and digits.startswith('1'):
            digits = digits[1:]
        return digits if len(digits) == 10 else ""

    def _normalize_zip(self, zip_code: Optional[str]) -> str:
        """Normalize ZIP to 5 digits."""
        if not zip_code:
            return ""
        digits = re.sub(r'\D', '', zip_code)
        return digits[:5] if len(digits) >= 5 else ""

    def _extract_house_number(self, address: Optional[str]) -> str:
        """Extract house number from address."""
        if not address:
            return ""
        match = re.match(r'^(\d+)\s', address)
        return match.group(1) if match else ""

    def _normalize_address_for_comparison(
        self,
        addr: Optional[str],
        city: Optional[str],
        state: Optional[str],
        zip_code: Optional[str],
    ) -> str:
        """Create normalized address string for comparison."""
        parts = [
            (addr or "").lower().strip(),
            (city or "").lower().strip(),
            (state or "").lower().strip(),
            self._normalize_zip(zip_code),
        ]
        return "|".join(p for p in parts if p)

    def _compute_name_similarity(self, name1: str, name2: str) -> float:
        """
        Compute name similarity using Damerau-Levenshtein distance.

        Returns value between 0.0 (no match) and 1.0 (exact match).
        """
        if not name1 or not name2:
            return 0.0

        n1 = name1.lower().strip()
        n2 = name2.lower().strip()

        if n1 == n2:
            return 1.0

        if HAS_LEVENSHTEIN:
            # Use proper Levenshtein ratio (0.0 to 1.0)
            return Levenshtein.ratio(n1, n2)
        else:
            # Fallback: simple character overlap ratio
            max_len = max(len(n1), len(n2))
            if max_len == 0:
                return 1.0
            matches = sum(c1 == c2 for c1, c2 in zip(n1, n2))
            return matches / max_len
