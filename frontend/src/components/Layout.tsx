
import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Button } from '@/components/ui/button';
import {
  BeakerIcon,
  ClipboardCheck,
  Activity,
  Sliders,
  Search
} from 'lucide-react';

interface LayoutProps {
  children: React.ReactNode;
}

const Layout: React.FC<LayoutProps> = ({ children }) => {
  const location = useLocation();

  const navItems = [
    { path: '/', label: 'Home', icon: <Search className="h-4 w-4 mr-2" /> },
    { path: '/generator', label: 'Generator', icon: <BeakerIcon className="h-4 w-4 mr-2" /> },
    { path: '/lipinski', label: 'Lipinski', icon: <ClipboardCheck className="h-4 w-4 mr-2" /> },
    { path: '/binding', label: 'Binding', icon: <Activity className="h-4 w-4 mr-2" /> },
    { path: '/admet', label: 'ADMET', icon: <Sliders className="h-4 w-4 mr-2" /> },
  ];

  return (
    <div className="min-h-screen flex flex-col bg-background text-foreground molecule-bg">
      {/* Header */}
      <header className="sticky top-0 z-10 border-b border-border/40 bg-background/80 backdrop-blur-md shadow-sm">
        <div className="container mx-auto px-4 sm:px-6">
          <div className="flex justify-between items-center h-16">
            <Link to="/" className="flex items-center gap-3 group">
              <div className="bg-primary/20 text-primary p-1.5 rounded-md border border-primary/20 group-hover:shadow-[0_0_15px_rgba(59,130,246,0.5)] transition-all">
                <BeakerIcon className="h-5 w-5" />
              </div>
              <span className="text-xl font-semibold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-cyan-400">MedDrug Agent</span>
            </Link>

            <div className="flex items-center gap-4">
              <Button
                variant="default"
                size="sm"
                asChild
                className="bg-primary hover:bg-primary/90 text-primary-foreground shadow-[0_0_10px_rgba(59,130,246,0.5)] hover:shadow-[0_0_20px_rgba(59,130,246,0.7)] transition-all"
              >
                <a
                  href="https://pubchem.ncbi.nlm.nih.gov/"
                  target="_blank"
                  rel="noreferrer"
                >
                  Drug Discovery
                </a>
              </Button>
            </div>
          </div>
        </div>
      </header>

      {/* Navigation */}
      <div className="container mx-auto px-4 sm:px-6 pt-4">
        <nav className="flex overflow-x-auto pb-2 hide-scrollbar">
          <div className="flex space-x-1 p-1 bg-secondary/30 backdrop-blur-sm rounded-lg border border-white/5">
            {navItems.map((item) => (
              <Button
                key={item.path}
                variant={location.pathname === item.path ? "default" : "ghost"}
                size="sm"
                asChild
                className={
                  location.pathname === item.path
                    ? "bg-primary text-primary-foreground shadow-[0_0_10px_rgba(59,130,246,0.4)]"
                    : "text-muted-foreground hover:text-foreground hover:bg-white/5"
                }
              >
                <Link to={item.path} className="flex items-center">
                  {item.icon}
                  {item.label}
                </Link>
              </Button>
            ))}
          </div>
        </nav>
      </div>

      {/* Main content */}
      <main className="flex-grow container mx-auto px-4 sm:px-6 py-8">
        <div className="max-w-7xl mx-auto">
          {children}
        </div>
      </main>

      {/* Footer */}
      <footer className="py-6 border-t border-border/40 bg-background/50 backdrop-blur-sm">
        <div className="container mx-auto px-4 sm:px-6">
          <div className="flex flex-col md:flex-row justify-between items-center">
            <div className="text-sm text-muted-foreground mb-4 md:mb-0">
              © 2025 MedDrug Agent - AI-Powered Drug Discovery Tool
            </div>
            <div className="flex items-center space-x-4">
              <Button variant="link" size="sm" className="text-muted-foreground hover:text-primary">
                API Documentation
              </Button>
              <Button variant="link" size="sm" className="text-muted-foreground hover:text-primary">
                Privacy Policy
              </Button>
              <Button variant="link" size="sm" className="text-muted-foreground hover:text-primary">
                Terms of Service
              </Button>
            </div>
          </div>
        </div>
      </footer>
    </div>
  );
};

export default Layout;
