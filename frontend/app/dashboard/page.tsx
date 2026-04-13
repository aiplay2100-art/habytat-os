'use client';
import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';

const ROLE_LABELS: Record<string, string> = {
  super_admin: '🛡️ Super Admin',
  department_head: '🏢 Department Head',
  manager: '📊 Manager',
  executive: '💼 Executive',
  analyst: '📈 Analyst',
};

export default function DashboardPage() {
  const router = useRouter();
  const [user, setUser] = useState<any>(null);
  const [summary, setSummary] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const stored = localStorage.getItem('habytat_user');
    if (!stored) { router.push('/login'); return; }
    const u = JSON.parse(stored);
    setUser(u);
    
    // Load dashboard data (mock for now)
    setSummary({
      active_kpis: 12,
      tasks_completed: 8,
      alerts: 3,
      team_performance: 78,
    });
    setLoading(false);
  }, [router]);

  if (loading || !user) return <div className="p-8">Loading...</div>;

  const cards = [
    { label: 'Active KPIs', value: summary?.active_kpis ?? 0, icon: '🎯', color: 'bg-blue-50 border-blue-200' },
    { label: 'Tasks Completed', value: summary?.tasks_completed ?? 0, icon: '✅', color: 'bg-green-50 border-green-200' },
    { label: 'Active Alerts', value: summary?.alerts ?? 0, icon: '🚨', color: 'bg-red-50 border-red-200' },
    { label: 'Team Performance', value: `${summary?.team_performance ?? 0}%`, icon: '📊', color: 'bg-purple-50 border-purple-200' },
  ];

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b px-6 py-4 flex justify-between items-center">
        <div>
          <h1 className="text-xl font-bold text-gray-800">🏢 Habytat OS</h1>
          <p className="text-sm text-gray-500">{ROLE_LABELS[user.role] || user.role}</p>
        </div>
        <div className="flex items-center gap-4">
          <span className="text-sm text-gray-600">{user.name}</span>
          <button onClick={() => { localStorage.clear(); router.push('/login'); }} className="text-sm text-red-500 hover:underline">Logout</button>
        </div>
      </header>

      <div className="p-6">
        {/* Stats Grid */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          {cards.map((card) => (
            <div key={card.label} className={`rounded-xl p-5 border ${card.color}`}>
              <div className="text-2xl mb-2">{card.icon}</div>
              <div className="text-2xl font-bold text-gray-800">{card.value}</div>
              <div className="text-sm text-gray-500">{card.label}</div>
            </div>
          ))}
        </div>

        {/* Quick Actions */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
          {[
            { label: '🎯 My KPIs', href: '/dashboard/kpis' },
            { label: '✅ Tasks', href: '/dashboard/tasks' },
            { label: '🚨 Alerts', href: '/dashboard/alerts' },
            { label: '👥 Team', href: '/dashboard/team' },
          ].map((action) => (
            <a key={action.href} href={action.href} className="bg-white rounded-xl p-5 border hover:shadow-lg transition text-center">
              <div className="text-lg font-semibold text-gray-700">{action.label}</div>
            </a>
          ))}
        </div>

        {/* Role-specific content */}
        {(user.role === 'manager' || user.role === 'department_head' || user.role === 'super_admin') && (
          <div className="bg-white rounded-xl p-5 border mb-6">
            <h2 className="text-lg font-bold mb-4">👥 Team Overview</h2>
            <p className="text-gray-500 text-sm">View and manage your team's performance, assign KPIs, and track progress.</p>
          </div>
        )}

        {(user.role === 'executive' || user.role === 'analyst') && (
          <div className="bg-white rounded-xl p-5 border mb-6">
            <h2 className="text-lg font-bold mb-4">📈 My Performance</h2>
            <p className="text-gray-500 text-sm">Track your assigned KPIs, update task progress, and log daily activities.</p>
          </div>
        )}

        {user.role === 'super_admin' && (
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-6">
            {[
              { label: '👤 Users', href: '/admin/users' },
              { label: '🏢 Departments', href: '/admin/departments' },
              { label: '📋 All KPIs', href: '/admin/kpis' },
              { label: '📝 CMS', href: '/admin/cms' },
            ].map((action) => (
              <a key={action.href} href={action.href} className="bg-gray-100 rounded-xl p-5 border hover:shadow-lg transition text-center">
                <div className="text-lg font-semibold text-gray-700">{action.label}</div>
              </a>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
