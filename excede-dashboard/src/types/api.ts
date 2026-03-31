// API Response Types
export interface PaginatedResponse<T> {
  count: number
  next: string | null
  previous: string | null
  results: T[]
}

export interface APIError {
  detail: string
  error?: string
  request_id?: string
}

// Data Models
export interface Branch {
  brn_id: string
  brn_name: string
  brn_desc: string | null
  active: boolean
  weekly_labor_goal: string | null
  weekly_parts_goal: string | null
  weekly_total_goal: string | null
  synced_at: string
  created_at: string
}

export interface Employee {
  emp_id: string
  emp_fname: string
  emp_lname: string
  emp_title: string | null
  brn_id: string
  active: boolean
  full_name: string
  synced_at: string
  created_at: string
}

export interface EmployeePunch {
  id: number
  emp_id: string
  emp_name?: string
  brn_id: string
  punch_in: string
  punch_out: string | null
  duration_hours: number | null
  synced_at: string
  created_at: string
}

export interface Customer {
  cus_id: string
  cus_name: string
  cus_fname: string | null
  cus_lname: string | null
  cus_phone: string | null
  cus_email: string | null
  cus_address: string | null
  cus_city: string | null
  cus_state: string | null
  cus_zip: string | null
  active: boolean
  synced_at: string
  created_at: string
}

export interface ServiceOrder {
  id: string
  brn_id: string
  brn_name?: string
  cus_id: string | null
  emp_id: string | null
  date_invoice: string
  date_closed: string | null
  amt_labor: string
  amt_parts: string
  amt_total: string
  labor_profit: string
  parts_profit: string
  total_profit: string
  status_code: string | null
  estimate: boolean
  operations?: ServiceOrderOperation[]
  items?: ServiceOrderItem[]
  synced_at: string
  created_at: string
}

export interface ServiceOrderOperation {
  id: number
  so_id: string
  description: string
  labor_amount: string
  tech_id: string | null
  hours: string | null
  created_at: string
}

export interface ServiceOrderItem {
  id: number
  so_id: string
  part_number: string | null
  description: string
  quantity: number
  unit_price: string
  extended_price: string
  created_at: string
}

export interface PartsOrder {
  id: string
  brn_id: string
  brn_name?: string
  po_number: string | null
  vendor: string | null
  date_ordered: string
  date_received: string | null
  amt_total: string
  status: string | null
  synced_at: string
  created_at: string
}

export interface PartsTransfer {
  id: string
  from_brn_id: string
  to_brn_id: string
  from_branch_name?: string
  to_branch_name?: string
  date_transfer: string
  amt_total: string
  status: string | null
  synced_at: string
  created_at: string
}

// Dashboard Statistics
export interface DashboardStats {
  service_orders: {
    total_orders: number
    total_revenue: string
    avg_order_value: string
    labor_revenue: string
    parts_revenue: string
    labor_profit: string
    parts_profit: string
    total_profit: string
  }
  parts_orders: {
    total_orders: number
    total_amount: string
  }
  customers: {
    total_customers: number
    active_customers: number
  }
  employees: {
    total_employees: number
    active_employees: number
    clocked_in: number
  }
  period: {
    start_date: string
    end_date: string
    days: number
  }
}

// Revenue Analytics
export interface RevenueByPeriod {
  period: string
  orders: number
  revenue: string
  labor_revenue: string
  parts_revenue: string
}

export interface SalesByBranch {
  brn_id: string
  brn_name: string
  total_orders: number
  total_revenue: string
  labor_revenue: string
  parts_revenue: string
  avg_order_value: string
}

export interface EmployeePerformance {
  emp_id: string
  emp_name: string
  brn_id: string
  total_orders: number
  total_revenue: string
  avg_order_value: string
  hours_worked: number
  revenue_per_hour: string
}

// Config
export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8888'
export const API_KEY = import.meta.env.VITE_API_KEY

export const defaultHeaders = {
  'Authorization': `ApiKey ${API_KEY}`,
  'Content-Type': 'application/json',
  'Accept': 'application/json; version=1.0'
}
