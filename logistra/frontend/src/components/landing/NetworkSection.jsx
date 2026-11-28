import React from 'react';
import { motion } from 'framer-motion';

const NetworkSection = () => {
  const hubs = [
    { name: 'NORTH HUB', location: 'Delhi NCR', top: '20%', left: '40%' },
    { name: 'WEST HUB', location: 'Mumbai', top: '50%', left: '30%' },
    { name: 'CENTRAL HUB', location: 'Hyderabad', top: '65%', left: '45%' },
    { name: 'EAST HUB', location: 'Kolkata', top: '45%', left: '70%' },
    { name: 'SOUTH HUB', location: 'Bengaluru', top: '80%', left: '40%' },
    { name: 'MID WEST HUB', location: 'Pune', top: '55%', left: '35%' },
  ];

  return (
    <section className="py-32 bg-logistra-secondary relative border-t border-logistra-surface">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-20">
          <h2 className="text-sm font-bold tracking-[0.3em] text-logistra-gold mb-4 uppercase">Global Network</h2>
          <h3 className="text-4xl md:text-5xl font-bold text-logistra-textPrimary leading-tight">
            ONE INVENTORY.<br />EVERY LOCATION.
          </h3>
          <p className="mt-6 text-logistra-textSecondary max-w-2xl mx-auto text-lg">
            Connect every warehouse, location and inventory movement through one intelligent network.
          </p>
        </div>

        <div className="flex flex-col lg:flex-row gap-12 items-center">
          {/* Network Visualization (Left) */}
          <div className="flex-1 w-full aspect-square md:aspect-[4/3] relative glass-panel overflow-hidden border border-logistra-surface p-8 bg-logistra-bg/50">
            {/* Pseudo Map background */}
            <div className="absolute inset-0 opacity-10 bg-[radial-gradient(circle_at_center,_var(--tw-gradient-stops))] from-logistra-muted to-transparent"></div>
            
            {/* Hubs */}
            {hubs.map((hub, index) => (
              <motion.div 
                key={index}
                initial={{ opacity: 0, scale: 0 }}
                whileInView={{ opacity: 1, scale: 1 }}
                viewport={{ once: true }}
                transition={{ delay: index * 0.1, duration: 0.5 }}
                className="absolute flex flex-col items-center gap-2 transform -translate-x-1/2 -translate-y-1/2"
                style={{ top: hub.top, left: hub.left }}
              >
                <div className="w-4 h-4 bg-logistra-gold rounded-full shadow-[0_0_15px_#D6A85F] relative">
                  <div className="absolute inset-0 bg-logistra-gold rounded-full animate-ping opacity-75"></div>
                </div>
                <div className="text-center">
                  <div className="text-xs font-bold text-logistra-textPrimary whitespace-nowrap">{hub.name}</div>
                  <div className="text-[10px] text-logistra-muted">{hub.location}</div>
                </div>
              </motion.div>
            ))}

            {/* Faux Connections (SVG) */}
            <svg className="absolute inset-0 w-full h-full pointer-events-none opacity-20">
              <line x1="40%" y1="20%" x2="45%" y2="65%" stroke="#D6A85F" strokeWidth="1" strokeDasharray="4 4" />
              <line x1="30%" y1="50%" x2="45%" y2="65%" stroke="#D6A85F" strokeWidth="1" strokeDasharray="4 4" />
              <line x1="70%" y1="45%" x2="45%" y2="65%" stroke="#D6A85F" strokeWidth="1" strokeDasharray="4 4" />
              <line x1="40%" y1="80%" x2="45%" y2="65%" stroke="#D6A85F" strokeWidth="1" strokeDasharray="4 4" />
              <line x1="35%" y1="55%" x2="30%" y2="50%" stroke="#D6A85F" strokeWidth="1" strokeDasharray="4 4" />
            </svg>
          </div>

          {/* Metrics (Right) */}
          <div className="w-full lg:w-1/3 flex flex-col gap-6">
            {[
              { label: 'Active Warehouses', value: '24', color: 'text-logistra-textPrimary' },
              { label: 'Units Tracked', value: '12.4M', color: 'text-logistra-gold' },
              { label: 'Active Transfers', value: '148', color: 'text-logistra-textPrimary' },
              { label: 'Network Accuracy', value: '99.67%', color: 'text-logistra-success' },
            ].map((metric, idx) => (
              <motion.div 
                key={idx}
                initial={{ opacity: 0, x: 20 }}
                whileInView={{ opacity: 1, x: 0 }}
                viewport={{ once: true }}
                transition={{ delay: idx * 0.1, duration: 0.5 }}
                className="p-6 glass-panel flex justify-between items-center bg-logistra-bg/80"
              >
                <span className="text-sm font-medium text-logistra-textSecondary uppercase tracking-wider">{metric.label}</span>
                <span className={`text-2xl font-bold ${metric.color}`}>{metric.value}</span>
              </motion.div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};

export default NetworkSection;
