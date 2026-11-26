import type { ReactNode } from 'react';

export function AppShell({ name, children }: { name: string; children?: ReactNode }) {
  return (
    <main className="app-shell">
      <header className="app-header">
        <span className="app-mark" aria-hidden="true">
          C
        </span>
        <div>
          <strong>CRM Platform</strong>
          <small>Engineering preview</small>
        </div>
      </header>
      <section className="app-content">
        <p className="eyebrow">Application initialized</p>
        <h1>{name}</h1>
        <p>
          This is a neutral starter shell. Product workflows will be added in their approved phase.
        </p>
        {children}
      </section>
      <footer>Phase Zero · Not a production CRM</footer>
    </main>
  );
}
