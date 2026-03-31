import { useQuery } from '@tanstack/react-query'
import { api } from '@/lib/api'
import { useDashboardStore } from '@/store/dashboardStore'

export const BranchSelector = () => {
  const { selectedBranchId, setSelectedBranchId } = useDashboardStore()

  const { data: branchesData, isLoading } = useQuery({
    queryKey: ['branches'],
    queryFn: () => api.getBranches({ page_size: 100 }),
    staleTime: 1000 * 60 * 10, // Cache for 10 minutes
  })

  if (isLoading) {
    return (
      <div className="text-sm text-gray-400">Loading branches...</div>
    )
  }

  const branches = branchesData?.results || []

  return (
    <div className="relative">
      <select
        value={selectedBranchId || ''}
        onChange={(e) => setSelectedBranchId(e.target.value || null)}
        className="bg-dark-card border border-white/20 text-white px-4 py-2 pr-8 rounded-lg focus:outline-none focus:border-primary-500 transition-colors cursor-pointer appearance-none"
      >
        <option value="">All Branches</option>
        {branches.map((branch) => (
          <option key={branch.brn_id} value={branch.brn_id}>
            {branch.brn_name} ({branch.brn_id})
          </option>
        ))}
      </select>
      <div className="absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none text-gray-400">
        ▼
      </div>
    </div>
  )
}
