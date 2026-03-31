import { create } from 'zustand'
import { persist } from 'zustand/middleware'

interface DashboardState {
  selectedBranchId: string | null
  setSelectedBranchId: (branchId: string | null) => void
}

export const useDashboardStore = create<DashboardState>()(
  persist(
    (set) => ({
      selectedBranchId: null, // null means "All Branches"
      setSelectedBranchId: (branchId) => set({ selectedBranchId: branchId }),
    }),
    {
      name: 'dashboard-storage',
    }
  )
)
