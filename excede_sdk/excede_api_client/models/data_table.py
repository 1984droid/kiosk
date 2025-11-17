from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.serialization_format import SerializationFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.culture_info import CultureInfo
    from ..models.data_column import DataColumn
    from ..models.data_set import DataSet
    from ..models.data_table_extended_properties_type_0 import DataTableExtendedPropertiesType0
    from ..models.i_container import IContainer
    from ..models.i_site import ISite


T = TypeVar("T", bound="DataTable")


@_attrs_define
class DataTable:
    container: IContainer | Unset = UNSET
    design_mode: bool | Unset = UNSET
    case_sensitive: bool | Unset = UNSET
    is_initialized: bool | Unset = UNSET
    remoting_format: SerializationFormat | Unset = UNSET
    child_relations: list[Any] | None | Unset = UNSET
    columns: list[Any] | None | Unset = UNSET
    constraints: list[Any] | None | Unset = UNSET
    data_set: DataSet | Unset = UNSET
    default_view: list[Any] | None | Unset = UNSET
    display_expression: None | str | Unset = ""
    extended_properties: DataTableExtendedPropertiesType0 | None | Unset = UNSET
    has_errors: bool | Unset = UNSET
    locale: CultureInfo | Unset = UNSET
    minimum_capacity: int | Unset = 50
    parent_relations: list[Any] | None | Unset = UNSET
    primary_key: list[DataColumn] | None | Unset = UNSET
    rows: list[Any] | None | Unset = UNSET
    table_name: None | str | Unset = ""
    namespace: None | str | Unset = UNSET
    prefix: None | str | Unset = ""
    site: ISite | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.data_table_extended_properties_type_0 import DataTableExtendedPropertiesType0

        container: dict[str, Any] | Unset = UNSET
        if not isinstance(self.container, Unset):
            container = self.container.to_dict()

        design_mode = self.design_mode

        case_sensitive = self.case_sensitive

        is_initialized = self.is_initialized

        remoting_format: str | Unset = UNSET
        if not isinstance(self.remoting_format, Unset):
            remoting_format = self.remoting_format.value

        child_relations: list[Any] | None | Unset
        if isinstance(self.child_relations, Unset):
            child_relations = UNSET
        elif isinstance(self.child_relations, list):
            child_relations = self.child_relations

        else:
            child_relations = self.child_relations

        columns: list[Any] | None | Unset
        if isinstance(self.columns, Unset):
            columns = UNSET
        elif isinstance(self.columns, list):
            columns = self.columns

        else:
            columns = self.columns

        constraints: list[Any] | None | Unset
        if isinstance(self.constraints, Unset):
            constraints = UNSET
        elif isinstance(self.constraints, list):
            constraints = self.constraints

        else:
            constraints = self.constraints

        data_set: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_set, Unset):
            data_set = self.data_set.to_dict()

        default_view: list[Any] | None | Unset
        if isinstance(self.default_view, Unset):
            default_view = UNSET
        elif isinstance(self.default_view, list):
            default_view = self.default_view

        else:
            default_view = self.default_view

        display_expression: None | str | Unset
        if isinstance(self.display_expression, Unset):
            display_expression = UNSET
        else:
            display_expression = self.display_expression

        extended_properties: dict[str, Any] | None | Unset
        if isinstance(self.extended_properties, Unset):
            extended_properties = UNSET
        elif isinstance(self.extended_properties, DataTableExtendedPropertiesType0):
            extended_properties = self.extended_properties.to_dict()
        else:
            extended_properties = self.extended_properties

        has_errors = self.has_errors

        locale: dict[str, Any] | Unset = UNSET
        if not isinstance(self.locale, Unset):
            locale = self.locale.to_dict()

        minimum_capacity = self.minimum_capacity

        parent_relations: list[Any] | None | Unset
        if isinstance(self.parent_relations, Unset):
            parent_relations = UNSET
        elif isinstance(self.parent_relations, list):
            parent_relations = self.parent_relations

        else:
            parent_relations = self.parent_relations

        primary_key: list[dict[str, Any]] | None | Unset
        if isinstance(self.primary_key, Unset):
            primary_key = UNSET
        elif isinstance(self.primary_key, list):
            primary_key = []
            for primary_key_type_0_item_data in self.primary_key:
                primary_key_type_0_item = primary_key_type_0_item_data.to_dict()
                primary_key.append(primary_key_type_0_item)

        else:
            primary_key = self.primary_key

        rows: list[Any] | None | Unset
        if isinstance(self.rows, Unset):
            rows = UNSET
        elif isinstance(self.rows, list):
            rows = self.rows

        else:
            rows = self.rows

        table_name: None | str | Unset
        if isinstance(self.table_name, Unset):
            table_name = UNSET
        else:
            table_name = self.table_name

        namespace: None | str | Unset
        if isinstance(self.namespace, Unset):
            namespace = UNSET
        else:
            namespace = self.namespace

        prefix: None | str | Unset
        if isinstance(self.prefix, Unset):
            prefix = UNSET
        else:
            prefix = self.prefix

        site: dict[str, Any] | Unset = UNSET
        if not isinstance(self.site, Unset):
            site = self.site.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if container is not UNSET:
            field_dict["Container"] = container
        if design_mode is not UNSET:
            field_dict["DesignMode"] = design_mode
        if case_sensitive is not UNSET:
            field_dict["CaseSensitive"] = case_sensitive
        if is_initialized is not UNSET:
            field_dict["IsInitialized"] = is_initialized
        if remoting_format is not UNSET:
            field_dict["RemotingFormat"] = remoting_format
        if child_relations is not UNSET:
            field_dict["ChildRelations"] = child_relations
        if columns is not UNSET:
            field_dict["Columns"] = columns
        if constraints is not UNSET:
            field_dict["Constraints"] = constraints
        if data_set is not UNSET:
            field_dict["DataSet"] = data_set
        if default_view is not UNSET:
            field_dict["DefaultView"] = default_view
        if display_expression is not UNSET:
            field_dict["DisplayExpression"] = display_expression
        if extended_properties is not UNSET:
            field_dict["ExtendedProperties"] = extended_properties
        if has_errors is not UNSET:
            field_dict["HasErrors"] = has_errors
        if locale is not UNSET:
            field_dict["Locale"] = locale
        if minimum_capacity is not UNSET:
            field_dict["MinimumCapacity"] = minimum_capacity
        if parent_relations is not UNSET:
            field_dict["ParentRelations"] = parent_relations
        if primary_key is not UNSET:
            field_dict["PrimaryKey"] = primary_key
        if rows is not UNSET:
            field_dict["Rows"] = rows
        if table_name is not UNSET:
            field_dict["TableName"] = table_name
        if namespace is not UNSET:
            field_dict["Namespace"] = namespace
        if prefix is not UNSET:
            field_dict["Prefix"] = prefix
        if site is not UNSET:
            field_dict["Site"] = site

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.culture_info import CultureInfo
        from ..models.data_column import DataColumn
        from ..models.data_set import DataSet
        from ..models.data_table_extended_properties_type_0 import DataTableExtendedPropertiesType0
        from ..models.i_container import IContainer
        from ..models.i_site import ISite

        d = dict(src_dict)
        _container = d.pop("Container", UNSET)
        container: IContainer | Unset
        if isinstance(_container, Unset):
            container = UNSET
        else:
            container = IContainer.from_dict(_container)

        design_mode = d.pop("DesignMode", UNSET)

        case_sensitive = d.pop("CaseSensitive", UNSET)

        is_initialized = d.pop("IsInitialized", UNSET)

        _remoting_format = d.pop("RemotingFormat", UNSET)
        remoting_format: SerializationFormat | Unset
        if isinstance(_remoting_format, Unset):
            remoting_format = UNSET
        else:
            remoting_format = SerializationFormat(_remoting_format)

        def _parse_child_relations(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                child_relations_type_0 = cast(list[Any], data)

                return child_relations_type_0
            except:  # noqa: E722
                pass
            return cast(list[Any] | None | Unset, data)

        child_relations = _parse_child_relations(d.pop("ChildRelations", UNSET))

        def _parse_columns(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                columns_type_0 = cast(list[Any], data)

                return columns_type_0
            except:  # noqa: E722
                pass
            return cast(list[Any] | None | Unset, data)

        columns = _parse_columns(d.pop("Columns", UNSET))

        def _parse_constraints(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                constraints_type_0 = cast(list[Any], data)

                return constraints_type_0
            except:  # noqa: E722
                pass
            return cast(list[Any] | None | Unset, data)

        constraints = _parse_constraints(d.pop("Constraints", UNSET))

        _data_set = d.pop("DataSet", UNSET)
        data_set: DataSet | Unset
        if isinstance(_data_set, Unset):
            data_set = UNSET
        else:
            data_set = DataSet.from_dict(_data_set)

        def _parse_default_view(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                default_view_type_0 = cast(list[Any], data)

                return default_view_type_0
            except:  # noqa: E722
                pass
            return cast(list[Any] | None | Unset, data)

        default_view = _parse_default_view(d.pop("DefaultView", UNSET))

        def _parse_display_expression(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_expression = _parse_display_expression(d.pop("DisplayExpression", UNSET))

        def _parse_extended_properties(data: object) -> DataTableExtendedPropertiesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                extended_properties_type_0 = DataTableExtendedPropertiesType0.from_dict(data)

                return extended_properties_type_0
            except:  # noqa: E722
                pass
            return cast(DataTableExtendedPropertiesType0 | None | Unset, data)

        extended_properties = _parse_extended_properties(d.pop("ExtendedProperties", UNSET))

        has_errors = d.pop("HasErrors", UNSET)

        _locale = d.pop("Locale", UNSET)
        locale: CultureInfo | Unset
        if isinstance(_locale, Unset):
            locale = UNSET
        else:
            locale = CultureInfo.from_dict(_locale)

        minimum_capacity = d.pop("MinimumCapacity", UNSET)

        def _parse_parent_relations(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                parent_relations_type_0 = cast(list[Any], data)

                return parent_relations_type_0
            except:  # noqa: E722
                pass
            return cast(list[Any] | None | Unset, data)

        parent_relations = _parse_parent_relations(d.pop("ParentRelations", UNSET))

        def _parse_primary_key(data: object) -> list[DataColumn] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                primary_key_type_0 = []
                _primary_key_type_0 = data
                for primary_key_type_0_item_data in _primary_key_type_0:
                    primary_key_type_0_item = DataColumn.from_dict(primary_key_type_0_item_data)

                    primary_key_type_0.append(primary_key_type_0_item)

                return primary_key_type_0
            except:  # noqa: E722
                pass
            return cast(list[DataColumn] | None | Unset, data)

        primary_key = _parse_primary_key(d.pop("PrimaryKey", UNSET))

        def _parse_rows(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = cast(list[Any], data)

                return rows_type_0
            except:  # noqa: E722
                pass
            return cast(list[Any] | None | Unset, data)

        rows = _parse_rows(d.pop("Rows", UNSET))

        def _parse_table_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        table_name = _parse_table_name(d.pop("TableName", UNSET))

        def _parse_namespace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        namespace = _parse_namespace(d.pop("Namespace", UNSET))

        def _parse_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prefix = _parse_prefix(d.pop("Prefix", UNSET))

        _site = d.pop("Site", UNSET)
        site: ISite | Unset
        if isinstance(_site, Unset):
            site = UNSET
        else:
            site = ISite.from_dict(_site)

        data_table = cls(
            container=container,
            design_mode=design_mode,
            case_sensitive=case_sensitive,
            is_initialized=is_initialized,
            remoting_format=remoting_format,
            child_relations=child_relations,
            columns=columns,
            constraints=constraints,
            data_set=data_set,
            default_view=default_view,
            display_expression=display_expression,
            extended_properties=extended_properties,
            has_errors=has_errors,
            locale=locale,
            minimum_capacity=minimum_capacity,
            parent_relations=parent_relations,
            primary_key=primary_key,
            rows=rows,
            table_name=table_name,
            namespace=namespace,
            prefix=prefix,
            site=site,
        )

        return data_table
