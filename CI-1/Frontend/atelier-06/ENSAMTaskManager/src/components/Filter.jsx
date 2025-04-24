import React, { useContext } from 'react';
import { TaskContext } from '../context/TaskContext';
const Filter = () => {
  const { filter, setFilter } = useContext(TaskContext);
  return (
    <div className="filter">
      <button
        onClick={() => setFilter('all')}
        className={filter === 'all' ? 'active' : ''}
      >
        Toutes
      </button>
      <button
        onClick={() => setFilter('active')}
        className={filter === 'active' ? 'active' : ''}
      >
        Actives
      </button>
      <button
        onClick={() => setFilter('completed')}
        className={filter === 'completed' ? 'active' : ''}
      >
        Terminées
      </button>
    </div>
  );
};
export default Filter;
