/**
 * API Client for Excede Backend
 * Handles all API requests with authentication and error handling
 */

import {
  API_BASE_URL,
  defaultHeaders,
  type PaginatedResponse,
  type Branch,
  type Employee,
  type ServiceOrder,
  type Customer,
  type DashboardStats,
  type RevenueByPeriod,
  type SalesByBranch,
  type EmployeePerformance,
} from '@/types/api'

class APIClient {
  private baseURL: string
  private headers: Record<string, string>

  constructor() {
    this.baseURL = API_BASE_URL
    this.headers = defaultHeaders
  }

  private async request<T>(endpoint: string, options?: RequestInit): Promise<T> {
    const url = `${this.baseURL}${endpoint}`

    try {
      const response = await fetch(url, {
        ...options,
        headers: {
          ...this.headers,
          ...options?.headers,
        },
      })

      if (!response.ok) {
        const error = await response.json().catch(() => ({ detail: 'Unknown error' }))
        throw new Error(error.detail || `HTTP ${response.status}: ${response.statusText}`)
      }

      return response.json()
    } catch (error) {
      console.error(`API Error [${endpoint}]:`, error)
      throw error
    }
  }

  // Branches
  async getBranches(params?: { page?: number; page_size?: number }): Promise<PaginatedResponse<Branch>> {
    const queryString = new URLSearchParams(params as any).toString()
    return this.request(`/api/v1/branches/${queryString ? `?${queryString}` : ''}`)
  }

  async getBranch(id: string): Promise<Branch> {
    return this.request(`/api/v1/branches/${id}/`)
  }

  // Employees
  async getEmployees(params?: {
    page?: number
    page_size?: number
    brn_id?: string
    active?: boolean
  }): Promise<PaginatedResponse<Employee>> {
    const queryString = new URLSearchParams(params as any).toString()
    return this.request(`/api/v1/employees/${queryString ? `?${queryString}` : ''}`)
  }

  // Service Orders
  async getServiceOrders(params?: {
    page?: number
    page_size?: number
    brn_id?: string
    date_invoice_after?: string
    date_invoice_before?: string
  }): Promise<PaginatedResponse<ServiceOrder>> {
    const queryString = new URLSearchParams(params as any).toString()
    return this.request(`/api/v1/service-orders/${queryString ? `?${queryString}` : ''}`)
  }

  // Customers
  async getCustomers(params?: {
    page?: number
    page_size?: number
    search?: string
  }): Promise<PaginatedResponse<Customer>> {
    const queryString = new URLSearchParams(params as any).toString()
    return this.request(`/api/v1/customers/${queryString ? `?${queryString}` : ''}`)
  }

  // Dashboard & Analytics
  async getDashboardStats(params?: {
    days?: number
    brn_id?: string
    start_date?: string
    end_date?: string
  }): Promise<DashboardStats> {
    const queryString = new URLSearchParams(params as any).toString()
    return this.request(`/api/v1/reporting/dashboard/${queryString ? `?${queryString}` : ''}`)
  }

  async getRevenueByPeriod(params?: {
    period?: 'day' | 'week' | 'month' | 'year'
    days?: number
    brn_id?: string
    start_date?: string
    end_date?: string
  }): Promise<RevenueByPeriod[]> {
    const queryString = new URLSearchParams(params as any).toString()
    return this.request(`/api/v1/reporting/revenue-by-period/${queryString ? `?${queryString}` : ''}`)
  }

  async getSalesByBranch(params?: {
    days?: number
    start_date?: string
    end_date?: string
  }): Promise<SalesByBranch[]> {
    const queryString = new URLSearchParams(params as any).toString()
    return this.request(`/api/v1/reporting/sales-by-branch/${queryString ? `?${queryString}` : ''}`)
  }

  async getEmployeePerformance(params?: {
    period?: 'day' | 'week' | 'month'
    brn_id?: string
    days?: number
  }): Promise<EmployeePerformance[]> {
    const queryString = new URLSearchParams(params as any).toString()
    return this.request(`/api/v1/reporting/employee-performance/${queryString ? `?${queryString}` : ''}`)
  }

  // Health check
  async healthCheck(): Promise<{ status: string }> {
    return this.request('/health/')
  }
}

export const api = new APIClient()
