import { useQuery } from '@tanstack/react-query'
import { motion } from 'framer-motion'
import { api } from '@/lib/api'
import { AnimatedNumber } from '@/components/ui/AnimatedNumber'
import { LoadingSpinner } from '@/components/ui/LoadingSpinner'
import { useDashboardStore } from '@/store/dashboardStore'

export const DailyRevenueTracker = () => {
  const selectedBranchId = useDashboardStore((state) => state.selectedBranchId)

  const { data, isLoading, error } = useQuery({
    queryKey: ['dashboard', 'daily', selectedBranchId],
    queryFn: () => {
      // Only pass brn_id if a specific branch is selected
      const params: { days: number; brn_id?: string } = { days: 1 }
      if (selectedBranchId) {
        params.brn_id = selectedBranchId
      }
      return api.getDashboardStats(params)
    },
    refetchInterval: 30000, // Refresh every 30 seconds
  })

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-full">
        <LoadingSpinner size="lg" />
      </div>
    )
  }

  if (error) {
    return (
      <div className="flex items-center justify-center h-full text-danger">
        <div className="text-center">
          <div className="text-4xl mb-4">⚠️</div>
          <div className="text-xl">Failed to load data</div>
          <div className="text-sm text-gray-400 mt-2">
            {error instanceof Error ? error.message : 'Unknown error'}
          </div>
        </div>
      </div>
    )
  }

  if (!data) return null

  const totalRevenue = parseFloat(data.service_orders.total_revenue || '0')
  const laborRevenue = parseFloat(data.service_orders.labor_revenue || '0')
  const partsRevenue = parseFloat(data.service_orders.parts_revenue || '0')

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.95 }}
      animate={{ opacity: 1, scale: 1 }}
      exit={{ opacity: 0, scale: 1.05 }}
      transition={{ duration: 0.5 }}
      className="flex flex-col items-center justify-center h-full p-12 space-y-12"
    >
      {/* Title */}
      <div className="text-center">
        <h2 className="text-3xl font-bold text-gray-300 mb-2">Today's Revenue</h2>
        <p className="text-gray-500 text-sm">
          {new Date().toLocaleDateString('en-US', {
            weekday: 'long',
            year: 'numeric',
            month: 'long',
            day: 'numeric',
          })}
        </p>
      </div>

      {/* Main Revenue Display */}
      <div className="text-center">
        <div className="text-8xl font-bold text-white mb-4 text-shadow">
          <AnimatedNumber value={totalRevenue} prefix="$" decimals={0} />
        </div>
        <div className="text-2xl text-gray-400">
          {data.service_orders.total_orders} orders
        </div>
      </div>

      {/* Revenue Breakdown */}
      <div className="grid grid-cols-2 gap-12 w-full max-w-2xl">
        {/* Labor */}
        <motion.div
          initial={{ x: -20, opacity: 0 }}
          animate={{ x: 0, opacity: 1 }}
          transition={{ delay: 0.2 }}
          className="bg-dark-card/50 p-8 rounded-xl border border-primary-500/30 backdrop-blur"
        >
          <div className="text-sm text-gray-400 mb-2">Labor Revenue</div>
          <div className="text-4xl font-bold text-primary-400">
            <AnimatedNumber value={laborRevenue} prefix="$" decimals={0} />
          </div>
        </motion.div>

        {/* Parts */}
        <motion.div
          initial={{ x: 20, opacity: 0 }}
          animate={{ x: 0, opacity: 1 }}
          transition={{ delay: 0.3 }}
          className="bg-dark-card/50 p-8 rounded-xl border border-success/30 backdrop-blur"
        >
          <div className="text-sm text-gray-400 mb-2">Parts Revenue</div>
          <div className="text-4xl font-bold text-success">
            <AnimatedNumber value={partsRevenue} prefix="$" decimals={0} />
          </div>
        </motion.div>
      </div>

      {/* Average Order Value */}
      <motion.div
        initial={{ y: 20, opacity: 0 }}
        animate={{ y: 0, opacity: 1 }}
        transition={{ delay: 0.4 }}
        className="text-center"
      >
        <div className="text-sm text-gray-400 mb-1">Average Order Value</div>
        <div className="text-3xl font-bold text-info">
          <AnimatedNumber
            value={parseFloat(data.service_orders.avg_order_value || '0')}
            prefix="$"
            decimals={0}
          />
        </div>
      </motion.div>
    </motion.div>
  )
}
