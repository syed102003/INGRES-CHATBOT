import React from 'react';

const DataSourceTag = ({ assessmentYear, dataSource, dataConfidence }) => {
  if (!assessmentYear && !dataSource) return null;

  return (
    <div className="data-source-tag">
      {dataSource && (
        <span className="source-item" title="Data Source">
          📁 {dataSource}
        </span>
      )}
      {assessmentYear && (
        <span className="source-item" title="Assessment Year">
          📅 Assessment Year: {assessmentYear}
        </span>
      )}
      {dataConfidence && (
        <span className="source-item confidence-tag" title="Data Confidence">
          🏷️ {dataConfidence}
        </span>
      )}
    </div>
  );
};

export default DataSourceTag;
