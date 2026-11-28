import React from 'react';
import { motion } from 'framer-motion';
import { Package, Archive, Truck, ClipboardCheck, Scale, TrendingUp } from 'lucide-react';

const WorkflowSection = () => {
  const steps = [
    { icon: <Package size={24} />, title: "RECEIVE", desc: "Automated goods receipt and initial putaway routing." },
    { icon: <Archive size={24} />, title: "STORE", desc: "Intelligent bin allocation and capacity optimization." },
    { icon: <Truck size={24} />, title: "TRANSFER", desc: "Seamless inter-warehouse dispatch and receipt." },
    { icon: <ClipboardCheck size={24} />, title: "COUNT", desc: "Guided physical inventory counting and batch scanning." },
    { icon: <Scale size={24} />, title: "RECONCILE", desc: "System vs physical discrepancy detection and adjustment." },
    { icon: <TrendingUp size={24} />, title: "OPTIMIZE", desc: "AI-driven reorder points and dead stock alerts." }
  ];

  return (
    <section className="py-32 bg-logistra-bg relative">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-24">
          <h2 className="text-sm font-bold tracking-[0.3em] text-logistra-muted mb-4 uppercase">Workflow</h2>
          <h3 className="text-4xl md:text-5xl font-bold text-logistra-textPrimary leading-tight">
            EVERY MOVEMENT.<br />TELLS A STORY.
          </h3>
        </div>

        <div className="relative">
          {/* Connecting line */}
          <div className="hidden md:block absolute top-1/2 left-0 w-full h-px bg-logistra-surface -translate-y-1/2"></div>
          
          <div className="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-6 gap-8 relative z-10">
            {steps.map((step, idx) => (
              <motion.div 
                key={idx}
                initial={{ opacity: 0, y: 30 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: idx * 0.1, duration: 0.5 }}
                className="flex flex-col items-center text-center group"
              >
                <div className="w-16 h-16 rounded-full bg-logistra-surface flex items-center justify-center text-logistra-textSecondary mb-6 border border-logistra-muted/30 transition-all duration-300 group-hover:bg-logistra-gold group-hover:text-logistra-bg group-hover:border-logistra-gold group-hover:shadow-[0_0_20px_rgba(214,168,95,0.3)]">
                  {step.icon}
                </div>
                <h4 className="text-sm font-bold tracking-widest text-logistra-textPrimary mb-3 uppercase group-hover:text-logistra-gold transition-colors">{step.title}</h4>
                <p className="text-sm text-logistra-muted leading-relaxed px-2">{step.desc}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
};

export default WorkflowSection;
