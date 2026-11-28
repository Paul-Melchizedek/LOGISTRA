import React from 'react';

const Dashboard = () => {
  return (
    <div className="flex h-screen bg-logistra-bg text-logistra-textPrimary">
      {/* Sidebar */}
      <aside className="w-64 bg-logistra-surface border-r border-white/5 flex flex-col">
        <div className="p-6 border-b border-white/5">
          <h1 className="text-xl font-bold tracking-widest text-logistra-gold">LOGISTRA</h1>
          <p className="text-xs text-logistra-muted mt-1 uppercase tracking-wider">Command Center</p>
        </div>
        <div className="flex-1 overflow-y-auto p-4 space-y-2">
          {/* Simple navigation list for now */}
          <NavItem active>Dashboard</NavItem>
          <NavItem>Inventory</NavItem>
          <NavItem>Warehouses</NavItem>
          <NavItem>Products</NavItem>
          <NavItem>Stock Operations</NavItem>
          <NavItem>Transfers</NavItem>
          <NavItem>Reconciliation</NavItem>
          <NavItem>Orders</NavItem>
          <NavItem>Analytics</NavItem>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 flex flex-col overflow-hidden">
        <header className="h-16 border-b border-white/5 flex items-center justify-between px-8 bg-logistra-bg/50 backdrop-blur-sm z-10">
          <h2 className="text-lg font-medium">Overview</h2>
          <div className="flex items-center gap-4">
            <div className="w-8 h-8 rounded-full bg-logistra-surface border border-logistra-muted flex items-center justify-center">
              <span className="text-xs font-bold text-logistra-textPrimary">AD</span>
            </div>
          </div>
        </header>
        
        <div className="flex-1 overflow-y-auto p-8">
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
             <KpiCard title="Total Inventory" value="1.2M" trend="+2.4%" />
             <KpiCard title="Active Warehouses" value="24" />
             <KpiCard title="Pending Transfers" value="148" warning />
             <KpiCard title="Reconciliation Issues" value="12" danger />
          </div>
          
          <div className="glass-panel p-8 h-96 flex items-center justify-center border-logistra-surface">
             <span className="text-logistra-muted">Interactive Charts Area</span>
          </div>
        </div>
      </main>
    </div>
  );
};

const NavItem = ({ children, active }) => (
  <a href="#" className={`block px-4 py-2.5 rounded-lg text-sm font-medium transition-colors ${active ? 'bg-logistra-gold/10 text-logistra-gold' : 'text-logistra-textSecondary hover:bg-logistra-bg hover:text-logistra-textPrimary'}`}>
    {children}
  </a>
);

const KpiCard = ({ title, value, trend, warning, danger }) => (
  <div className={`p-6 glass-panel border ${danger ? 'border-logistra-danger/30 bg-logistra-danger/5' : warning ? 'border-logistra-warning/30 bg-logistra-warning/5' : 'border-logistra-surface'}`}>
    <h3 className="text-sm font-medium text-logistra-textSecondary uppercase tracking-wider mb-2">{title}</h3>
    <div className="flex items-end justify-between">
      <span className={`text-3xl font-bold ${danger ? 'text-logistra-danger' : warning ? 'text-logistra-warning' : 'text-logistra-textPrimary'}`}>{value}</span>
      {trend && <span className="text-sm text-logistra-success">{trend}</span>}
    </div>
  </div>
);

export default Dashboard;
