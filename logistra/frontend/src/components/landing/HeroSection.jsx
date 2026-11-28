import React from 'react';
import { motion } from 'framer-motion';

const HeroSection = () => {
  return (
    <section className="relative h-screen w-full flex items-center justify-center overflow-hidden">
      {/* Background with abstract cinematic warehouse aesthetic */}
      <div className="absolute inset-0 z-0">
        <div className="absolute inset-0 bg-logistra-bg opacity-90 z-10"></div>
        {/* Abstract shapes representing warehouse racks and lighting */}
        <motion.div 
          initial={{ opacity: 0, scale: 1.1 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 2, ease: "easeOut" }}
          className="absolute w-full h-full"
        >
          {/* Subtle gradient overlay to mimic deep warehouse shadows and warm lighting */}
          <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top,_var(--tw-gradient-stops))] from-logistra-surface/40 via-logistra-bg to-logistra-bg"></div>
          {/* Decorative vertical lines representing racks */}
          <div className="absolute top-0 left-1/4 w-px h-full bg-logistra-surface opacity-30"></div>
          <div className="absolute top-0 left-1/2 w-px h-full bg-logistra-surface opacity-30"></div>
          <div className="absolute top-0 left-3/4 w-px h-full bg-logistra-surface opacity-30"></div>
          
          {/* Floating gold particles */}
          <motion.div 
            animate={{ y: [0, -20, 0], opacity: [0.3, 0.6, 0.3] }}
            transition={{ duration: 5, repeat: Infinity, ease: "easeInOut" }}
            className="absolute top-1/3 left-1/3 w-32 h-32 bg-logistra-gold rounded-full filter blur-[100px] opacity-20"
          ></motion.div>
        </motion.div>
      </div>

      {/* Content */}
      <div className="relative z-20 text-center max-w-5xl px-6">
        <motion.h1 
          initial={{ y: 30, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ duration: 1, delay: 0.2 }}
          className="text-5xl md:text-7xl font-bold tracking-tight text-logistra-textPrimary leading-tight"
        >
          CONTROL<br />
          EVERY STOCK.<br />
          ACROSS<br />
          EVERY <span className="text-logistra-gold italic">WAREHOUSE.</span>
        </motion.h1>
        
        <motion.p 
          initial={{ y: 30, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ duration: 1, delay: 0.4 }}
          className="mt-8 text-lg md:text-xl text-logistra-textSecondary max-w-3xl mx-auto font-light leading-relaxed"
        >
          LOGISTRA is an intelligent multi-warehouse inventory platform designed to help organizations track, transfer, reconcile and optimize inventory across their entire warehouse network.
        </motion.p>
        
        <motion.div 
          initial={{ y: 30, opacity: 0 }}
          animate={{ y: 0, opacity: 1 }}
          transition={{ duration: 1, delay: 0.6 }}
          className="mt-12 flex flex-col sm:flex-row gap-6 justify-center items-center"
        >
          <a href="/dashboard" className="px-8 py-4 bg-logistra-gold text-logistra-bg font-semibold rounded-md transition-all duration-300 hover:bg-logistra-goldHighlight hover:shadow-[0_0_20px_rgba(214,168,95,0.4)] flex items-center gap-2">
            Explore LOGISTRA <span>→</span>
          </a>
          <button className="px-8 py-4 bg-transparent border-b border-logistra-textPrimary text-logistra-textPrimary font-medium transition-all duration-300 hover:text-logistra-gold hover:border-logistra-gold flex items-center gap-2">
            Watch the experience
          </button>
        </motion.div>
      </div>
    </section>
  );
};

export default HeroSection;
