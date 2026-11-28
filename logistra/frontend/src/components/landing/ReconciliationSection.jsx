import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { ShieldCheck, AlertTriangle } from 'lucide-react';

const ReconciliationSection = () => {
  const [step, setStep] = useState(0);

  useEffect(() => {
    const timer = setInterval(() => {
      setStep((prev) => (prev + 1) % 4);
    }, 3000);
    return () => clearInterval(timer);
  }, []);

  return (
    <section className="py-32 bg-logistra-secondary border-t border-logistra-surface">
      <div className="max-w-7xl mx-auto px-6">
        <div className="flex flex-col lg:flex-row gap-16 items-center">
          
          {/* Text Content */}
          <div className="w-full lg:w-1/2">
            <h2 className="text-sm font-bold tracking-[0.3em] text-logistra-gold mb-4 uppercase">Reconciliation</h2>
            <h3 className="text-4xl md:text-5xl font-bold text-logistra-textPrimary leading-tight mb-8">
              KNOW WHAT'S<br />ACTUALLY THERE.
            </h3>
            
            <div className="space-y-6">
              {[
                { title: "1. Physical Count", active: step === 0 },
                { title: "2. Difference Detected", active: step === 1 },
                { title: "3. Manager Review & Approval", active: step === 2 },
                { title: "4. System Adjustment & Audit", active: step === 3 },
              ].map((item, idx) => (
                <div key={idx} className={`flex items-center gap-4 transition-all duration-300 ${item.active ? 'opacity-100 pl-4 border-l-2 border-logistra-gold' : 'opacity-40 border-l-2 border-transparent'}`}>
                  <span className={`text-lg font-medium ${item.active ? 'text-logistra-gold' : 'text-logistra-textPrimary'}`}>
                    {item.title}
                  </span>
                </div>
              ))}
            </div>
            
            <p className="mt-10 text-logistra-muted leading-relaxed">
              LOGISTRA acts as the ultimate source of truth. When physical realities deviate from system records, our intelligent reconciliation engine highlights discrepancies, enforces approval workflows, and immutably logs adjustments.
            </p>
          </div>

          {/* Interactive Visualizer */}
          <div className="w-full lg:w-1/2 p-1 relative">
            {/* Glow effect behind */}
            <div className="absolute inset-0 bg-logistra-gold opacity-10 filter blur-[80px] rounded-full"></div>
            
            <div className="glass-panel p-8 relative z-10 bg-logistra-bg/90">
              <div className="mb-8 flex justify-between items-end border-b border-logistra-surface pb-4">
                <div>
                  <div className="text-xs text-logistra-muted uppercase tracking-widest mb-1">SKU: LGT-1994</div>
                  <div className="text-xl font-bold text-logistra-textPrimary">Premium Widget</div>
                </div>
                <div className="text-right">
                  <div className="text-xs text-logistra-muted uppercase tracking-widest mb-1">Status</div>
                  <AnimatePresence mode="wait">
                    {step < 1 ? (
                      <motion.div key="counting" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} className="text-logistra-info text-sm font-semibold flex items-center gap-1">Counting...</motion.div>
                    ) : (
                      <motion.div key="shortage" initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} className="text-logistra-danger text-sm font-semibold flex items-center gap-1"><AlertTriangle size={14}/> SHORTAGE</motion.div>
                    )}
                  </AnimatePresence>
                </div>
              </div>

              <div className="space-y-6">
                <div className="flex justify-between items-center p-4 bg-logistra-surface/50 rounded-lg">
                  <span className="text-logistra-textSecondary">System Stock</span>
                  <span className="text-2xl font-mono text-logistra-textPrimary">1,000</span>
                </div>
                
                <div className={`flex justify-between items-center p-4 rounded-lg transition-colors duration-500 ${step >= 1 ? 'bg-logistra-danger/10 border border-logistra-danger/30' : 'bg-logistra-surface/50'}`}>
                  <span className="text-logistra-textSecondary">Physical Stock</span>
                  <span className={`text-2xl font-mono transition-colors duration-500 ${step >= 1 ? 'text-logistra-danger' : 'text-logistra-textPrimary'}`}>
                    {step === 0 ? '---' : '970'}
                  </span>
                </div>

                <AnimatePresence>
                  {step >= 1 && (
                    <motion.div 
                      initial={{ opacity: 0, height: 0 }}
                      animate={{ opacity: 1, height: 'auto' }}
                      className="flex justify-between items-center p-4 bg-logistra-surface rounded-lg overflow-hidden"
                    >
                      <span className="text-logistra-textPrimary font-semibold">Difference</span>
                      <span className="text-2xl font-mono text-logistra-danger font-bold">-30</span>
                    </motion.div>
                  )}
                </AnimatePresence>

                <AnimatePresence>
                  {step >= 3 && (
                    <motion.div 
                      initial={{ opacity: 0, scale: 0.95 }}
                      animate={{ opacity: 1, scale: 1 }}
                      className="mt-6 p-4 bg-logistra-success/10 border border-logistra-success/30 rounded-lg flex items-center justify-center gap-3 text-logistra-success"
                    >
                      <ShieldCheck size={20} />
                      <span className="font-semibold text-sm">Adjustment Approved & Logged</span>
                    </motion.div>
                  )}
                </AnimatePresence>
              </div>
            </div>
          </div>
          
        </div>
      </div>
    </section>
  );
};

export default ReconciliationSection;
