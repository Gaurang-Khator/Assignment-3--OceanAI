import React, { useState } from 'react';
import axios from 'axios';

const ProjectForm = ({ onProjectCreated }) => {
  const [name, setName] = useState('');
  const [description, setDescription] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    const token = localStorage.getItem('token');
    try {
      await axios.post('http://localhost:8000/projects/', { name, description }, {
        headers: { Authorization: `Bearer ${token}` }
      });
      setName('');
      setDescription('');
      onProjectCreated();
    } catch (err) {
      console.error('Error creating project:', err);
    }
  };

  return (
    <div className="project-form">
      <h3>Create New Project</h3>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          placeholder="Project Name"
          value={name}
          onChange={(e) => setName(e.target.value)}
          required
        />
        <textarea
          placeholder="Project Description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
        />
        <button type="submit">Create Project</button>
      </form>
    </div>
  );
};

export default ProjectForm;
