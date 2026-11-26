import type { Meta, StoryObj } from '@storybook/react-vite';
import { AppShell } from './index';
const meta = {
  title: 'Foundation/AppShell',
  component: AppShell,
  args: { name: 'Dashboard' },
} satisfies Meta<typeof AppShell>;
export default meta;
type Story = StoryObj<typeof meta>;
export const Initialized: Story = {};
