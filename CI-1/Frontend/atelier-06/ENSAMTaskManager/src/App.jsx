import React, { useContext } from 'react';
import { TaskContext, TaskProvider } from './context/TaskContext';
import Header from './components/Header';
import TaskForm from './components/TaskForm';
import TaskList from './components/TaskList';
import Filter from './components/Filter';
import './App.css';

const CreateTaskForm = () => {
  const { addTask } = useContext(TaskContext);
  return <TaskForm onSubmit={addTask} />;
};

const App = () => {
  return (
    <TaskProvider>
      <div className="size-full bg-slate-100 p-6">
        <Header />
        <CreateTaskForm />
        <Filter />
        <TaskList />
      </div>
    </TaskProvider>
  );
};
export default App;
