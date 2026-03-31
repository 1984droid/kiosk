import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { DailyRevenueTracker } from '@/components/widgets/DailyRevenueTracker'
import { BranchSelector } from '@/components/ui/BranchSelector'

// Create a client
const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 1000 * 60 * 5, // 5 minutes
      refetchOnWindowFocus: false,
      retry: 2,
    },
  },
})

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <div className="w-full h-screen bg-gradient-to-br from-dark via-dark-lighter to-dark-card overflow-hidden">
        {/* Header */}
        <header className="bg-dark-card/50 backdrop-blur border-b border-white/10 px-8 py-4">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-white">Excede Live Dashboard</h1>
              <p className="text-sm text-gray-400">Real-time Business Metrics</p>
            </div>
            <div className="flex items-center gap-6">
              <BranchSelector />
              <div className="text-right">
                <div className="text-sm text-gray-400">
                  {new Date().toLocaleTimeString('en-US', {
                    hour: '2-digit',
                    minute: '2-digit',
                    second: '2-digit',
                  })}
                </div>
              </div>
            </div>
          </div>
        </header>

        {/* Main Content - Widget Display */}
        <main className="h-[calc(100vh-80px)]">
          <DailyRevenueTracker />
        </main>

        {/* Footer - Status Bar */}
        <footer className="absolute bottom-0 left-0 right-0 bg-dark-card/30 backdrop-blur border-t border-white/10 px-8 py-2">
          <div className="flex items-center justify-between text-xs text-gray-500">
            <div>Widget: Daily Revenue Tracker</div>
            <div className="flex items-center gap-4">
              <span className="flex items-center gap-2">
                <span className="w-2 h-2 bg-success rounded-full animate-pulse"></span>
                Connected
              </span>
              <span>Auto-rotating</span>
            </div>
          </div>
        </footer>
      </div>
    </QueryClientProvider>
  )
}

export default App
