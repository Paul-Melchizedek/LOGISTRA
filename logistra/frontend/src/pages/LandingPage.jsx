import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';
import HeroSection from '../components/landing/HeroSection';
import NetworkSection from '../components/landing/NetworkSection';
import WorkflowSection from '../components/landing/WorkflowSection';
import ReconciliationSection from '../components/landing/ReconciliationSection';

const LandingPage = () => {
  return (
    <div className="bg-logistra-bg min-h-screen w-full overflow-x-hidden text-logistra-textPrimary">
      {/* Navigation */}
      <nav className="fixed top-0 w-full z-50 glass-panel border-b-0 rounded-none bg-logistra-bg/50 px-8 py-4 flex justify-between items-center">
        <div className="text-2xl font-bold tracking-widest text-logistra-textPrimary">
          LOGISTRA
        </div>
        <div className="flex gap-6 items-center">
          <a href="#" className="text-sm font-medium hover:text-logistra-gold transition-colors">Platform</a>
          <a href="#" className="text-sm font-medium hover:text-logistra-gold transition-colors">Solutions</a>
          <a href="/dashboard" className="text-sm font-medium hover:text-logistra-gold transition-colors">Login</a>
          <button className="px-5 py-2 bg-logistra-surface border border-logistra-muted rounded text-sm hover:border-logistra-gold transition-all">
            Request Demo
          </button>
        </div>
      </nav>

      {/* Sections */}
      <HeroSection />
      <NetworkSection />
      <WorkflowSection />
      <ReconciliationSection />
      
      {/* Footer */}
      <footer className="py-12 border-t border-logistra-surface mt-20 text-center text-logistra-muted text-sm">
        <p>&copy; {new Date().getFullYear()} LOGISTRA. All rights reserved.</p>
      </footer>
    </div>
  );
};

export default LandingPage;
