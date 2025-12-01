import React, { useState } from 'react';
import ContentEditor from './ContentEditor';

const DocumentConfig = ({ project, token }) => {
  const [documentType, setDocumentType] = useState('docx');
  const [topic, setTopic] = useState('');
  const [structure, setStructure] = useState('');
  const [generatedContent, setGeneratedContent] = useState('');
  const [isGenerating, setIsGenerating] = useState(false);

  const handleGenerate = async () => {
    setIsGenerating(true);
    try {
      const response = await fetch('http://localhost:8000/generate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`
        },
        body: JSON.stringify({
          project_id: project.id,
          document_type: documentType,
          topic,
          structure
        })
      });
      const data = await response.json();
      setGeneratedContent(data.content);
    } catch (err) {
      console.error('Error generating content:', err);
    } finally {
      setIsGenerating(false);
    }
  };

  return (
    <div className="document-config">
      <h2>Configure Document for {project.name}</h2>
      <div className="config-form">
        <select value={documentType} onChange={(e) => setDocumentType(e.target.value)}>
          <option value="docx">Word Document (.docx)</option>
          <option value="pptx">PowerPoint (.pptx)</option>
        </select>
        <input
          type="text"
          placeholder="Topic"
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
        />
        <textarea
          placeholder="Document structure (e.g., Introduction, Body, Conclusion)"
          value={structure}
          onChange={(e) => setStructure(e.target.value)}
        />
        <button onClick={handleGenerate} disabled={isGenerating}>
          {isGenerating ? 'Generating...' : 'Generate Content'}
        </button>
      </div>
      {generatedContent && (
        <ContentEditor
          content={generatedContent}
          documentType={documentType}
          projectId={project.id}
          token={token}
        />
      )}
    </div>
  );
};

export default DocumentConfig;
