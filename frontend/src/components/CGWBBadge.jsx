import React from 'react';

const CGWBBadge = ({ category, stage, size = 'md' }) => {
  if (!category) return null;

  const categoryConfig = {
    'SAFE':           { emoji: '🟢', cssClass: 'cgwb-safe',           label: 'SAFE' },
    'SEMI-CRITICAL':  { emoji: '🟡', cssClass: 'cgwb-semi-critical',  label: 'SEMI-CRITICAL' },
    'CRITICAL':       { emoji: '🟠', cssClass: 'cgwb-critical',       label: 'CRITICAL' },
    'OVER-EXPLOITED': { emoji: '🔴', cssClass: 'cgwb-over-exploited', label: 'OVER-EXPLOITED' },
  };

  const config = categoryConfig[category.toUpperCase()] || {
    emoji: '⚪', cssClass: 'cgwb-unknown', label: category,
  };

  const tooltip = stage !== undefined && stage !== null
    ? `Stage: ${stage.toFixed ? stage.toFixed(2) : stage}% — ${config.label}`
    : config.label;

  return (
    <span
      className={`cgwb-badge ${config.cssClass} cgwb-${size}`}
      title={tooltip}
    >
      {config.emoji} {config.label}
    </span>
  );
};

export default CGWBBadge;
