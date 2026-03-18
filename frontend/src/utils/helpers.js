/**
 * Grid layout utilities
 */

// Responsive breakpoints
export const BREAKPOINTS = {
  mobile: 0,
  tablet: 768,
  desktop: 1024,
}

export const GRID_COLUMNS = {
  mobile: 4,
  tablet: 8,
  desktop: 12,
}

export function getBreakpoint(width) {
  if (width < BREAKPOINTS.tablet) return 'mobile'
  if (width < BREAKPOINTS.desktop) return 'tablet'
  return 'desktop'
}

export function getGridColumns(breakpoint) {
  return GRID_COLUMNS[breakpoint] || 12
}

export function calculateGridHeight(widgets, cellHeight = 80) {
  if (!widgets.length) return 0
  const maxBottom = Math.max(...widgets.map(w => w.layout.y + w.layout.height))
  return maxBottom * cellHeight
}

export function normalizePosition(position, from_cols, to_cols) {
  const scale = to_cols / from_cols
  return {
    x: Math.floor(position.x * scale),
    y: position.y,
    width: Math.max(1, Math.floor(position.width * scale)),
    height: position.height,
  }
}

/**
 * Chart color utilities
 */

export const CHART_COLORS = [
  '#3b82f6', // blue
  '#ef4444', // red
  '#10b981', // green
  '#f59e0b', // amber
  '#8b5cf6', // purple
  '#ec4899', // pink
  '#06b6d4', // cyan
  '#f97316', // orange
]

export function getChartColor(index) {
  return CHART_COLORS[index % CHART_COLORS.length]
}

/**
 * Date utilities
 */

export function formatDate(date) {
  return new Date(date).toLocaleDateString('en-US')
}

export function formatCurrency(value) {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency: 'USD',
  }).format(value)
}

export function formatNumber(value) {
  return new Intl.NumberFormat('en-US').format(value)
}
