const API_BASE = process.env.NEXT_PUBLIC_API_URL || '';

export async function apiRequest(endpoint: string, options: RequestInit = {}) {
  const token = typeof window !== 'undefined' ? localStorage.getItem('habytat_token') : '';
  
  const res = await fetch(`${API_BASE}${endpoint}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...options.headers,
    },
  });
  
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

// Auth
export const auth = {
  login: (email: string, password: string) => 
    apiRequest('/auth/login', { method: 'POST', body: JSON.stringify({ email, password }) }),
  register: (email: string, password: string, name: string) =>
    apiRequest('/auth/register', { method: 'POST', body: JSON.stringify({ email, password, name }) }),
  logout: () => localStorage.removeItem('habytat_token'),
};

// Users
export const users = {
  list: () => apiRequest('/users'),
  get: (id: string) => apiRequest(`/users/${id}`),
  create: (data: any) => apiRequest('/users', { method: 'POST', body: JSON.stringify(data) }),
  update: (id: string, data: any) => apiRequest(`/users/${id}`, { method: 'PUT', body: JSON.stringify(data) }),
  delete: (id: string) => apiRequest(`/users/${id}`, { method: 'DELETE' }),
};

// KPIs
export const kpis = {
  list: () => apiRequest('/kpis'),
  get: (id: string) => apiRequest(`/kpis/${id}`),
  create: (data: any) => apiRequest('/kpis', { method: 'POST', body: JSON.stringify(data) }),
  update: (id: string, data: any) => apiRequest(`/kpis/${id}`, { method: 'PUT', body: JSON.stringify(data) }),
  assign: (data: any) => apiRequest('/kpis/assign', { method: 'POST', body: JSON.stringify(data) }),
  performance: (assignmentId: string, achieved: number) => 
    apiRequest(`/kpis/${assignmentId}/performance`, { method: 'POST', body: JSON.stringify({ achieved }) }),
};

// Tasks
export const tasks = {
  list: (userId?: string) => apiRequest(userId ? `/tasks?user_id=${userId}` : '/tasks'),
  create: (data: any) => apiRequest('/tasks', { method: 'POST', body: JSON.stringify(data) }),
  update: (id: string, data: any) => apiRequest(`/tasks/${id}`, { method: 'PUT', body: JSON.stringify(data) }),
};

// KRIs
export const kris = {
  list: () => apiRequest('/kris'),
  create: (data: any) => apiRequest('/kris', { method: 'POST', body: JSON.stringify(data) }),
  update: (id: string, data: any) => apiRequest(`/kris/${id}`, { method: 'PUT', body: JSON.stringify(data) }),
};

// Alerts
export const alerts = {
  list: (userId?: string) => apiRequest(userId ? `/alerts?user_id=${userId}` : '/alerts'),
  acknowledge: (id: string) => apiRequest(`/alerts/${id}/acknowledge`, { method: 'POST' }),
};

// Leads
export const leads = {
  list: () => apiRequest('/leads'),
  create: (data: any) => apiRequest('/leads', { method: 'POST', body: JSON.stringify(data) }),
  update: (id: string, data: any) => apiRequest(`/leads/${id}`, { method: 'PUT', body: JSON.stringify(data) }),
};

// Content (CMS)
export const content = {
  list: () => apiRequest('/content'),
  get: (slug: string) => apiRequest(`/content/${slug}`),
  create: (data: any) => apiRequest('/content', { method: 'POST', body: JSON.stringify(data) }),
  update: (id: string, data: any) => apiRequest(`/content/${id}`, { method: 'PUT', body: JSON.stringify(data) }),
};

// Dashboard
export const dashboard = {
  summary: (userId: string) => apiRequest(`/dashboard/summary?user_id=${userId}`),
  team: (managerId: string) => apiRequest(`/dashboard/team?manager_id=${managerId}`),
};
