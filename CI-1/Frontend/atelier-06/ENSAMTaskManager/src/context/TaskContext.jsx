import React, { createContext, useState, useEffect } from 'react';

export const TaskContext = createContext();
export const TaskProvider = ({ children }) => {
  const [tasks, setTasks] = useState([]);
  const [filter, setFilter] = useState('all');
  const [init, setInit] = useState(false);

  useEffect(() => {
    const storedTasks = JSON.parse(localStorage.getItem('tasks')) || [];
    setTasks(storedTasks);
    setInit(true);
  }, []);
  useEffect(() => {
    if (!init) return;
    localStorage.setItem('tasks', JSON.stringify(tasks));
  }, [tasks, init]);

  const addTask = (text) => {
    setTasks([...tasks, { id: Date.now(), text, completed: false }]);
  };
  const editTask = (id, text) => {
    setTasks(tasks.map((task) => (task.id === id ? { ...task, text } : task)));
  };
  const deleteTask = (id) => {
    setTasks(tasks.filter((task) => task.id !== id));
  };
  const toggleTask = (id) => {
    setTasks(
      tasks.map((task) =>
        task.id === id ? { ...task, completed: !task.completed } : task
      )
    );
  };
  const filteredTasks = tasks.filter((task) => {
    if (filter === 'active') return !task.completed;
    if (filter === 'completed') return task.completed;
    return true;
  });
  return (
    <TaskContext.Provider
      value={{
        tasks: filteredTasks,
        addTask,
        editTask,
        deleteTask,
        toggleTask,
        filter,
        setFilter,
        init,
      }}
    >
      {children}
    </TaskContext.Provider>
  );
};
