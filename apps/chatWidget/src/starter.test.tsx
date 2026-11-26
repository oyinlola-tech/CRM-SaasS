import { h } from 'preact';
import renderToString from 'preact-render-to-string';
import { describe, expect, it } from 'vitest';
import { WidgetPreview } from './WidgetPreview';

describe('chat widget shell', () => {
  it('shows that conversations require a backend contract', () => {
    const html = renderToString(h(WidgetPreview, {}));
    expect(html).toContain('Widget shell ready');
    expect(html).toContain('before enabling customer conversations');
  });
});
