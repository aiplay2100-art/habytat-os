export type Role = 'super_admin' | 'department_head' | 'manager' | 'executive' | 'analyst';

export interface User {
  id: string;
  name: string;
  email: string;
  role: Role;
  department_id: string;
  manager_id?: string;
  status: boolean;
  created_at: string;
}

export interface Department {
  id: string;
  name: string;
}

export interface Role_ {
  id: string;
  name: Role;
  hierarchy_level: number;
}

export interface KPI {
  id: string;
  name: string;
  description: string;
  formula: string;
  frequency: 'daily' | 'weekly' | 'monthly' | 'quarterly';
  department_id: string;
  weightage: number;
}

export interface KPIAssignment {
  id: string;
  user_id: string;
  kpi_id: string;
  baseline: number;
  target: number;
  period_start: string;
  period_end: string;
}

export interface KPIPerformance {
  id: string;
  assignment_id: string;
  achieved: number;
  difference: number;
  status: 'on_track' | 'at_risk' | 'off_track' | 'achieved';
  updated_at: string;
}

export interface Task {
  id: string;
  user_id: string;
  kpi_id?: string;
  title: string;
  status: 'pending' | 'in_progress' | 'completed' | 'overdue';
  due_date: string;
}

export interface MicroTask {
  id: string;
  task_id: string;
  description: string;
  status: 'pending' | 'completed';
}

export interface KRI {
  id: string;
  name: string;
  threshold: number;
  condition: 'gt' | 'lt' | 'eq' | 'gte' | 'lte';
  severity: 'low' | 'medium' | 'high' | 'critical';
}

export interface Alert {
  id: string;
  user_id: string;
  kri_id?: string;
  message: string;
  status: 'active' | 'acknowledged' | 'resolved';
  created_at: string;
}

export interface Lead {
  id: string;
  name: string;
  phone: string;
  assigned_to: string;
  status: 'new' | 'contacted' | 'qualified' | 'converted' | 'lost';
  source: string;
  created_at: string;
}
