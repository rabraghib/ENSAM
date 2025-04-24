import React, { useContext } from 'react';
import Task from './Task';
import { TaskContext } from '../context/TaskContext';

const TaskList = () => {
  const { tasks, onDelete, onToggle } = useContext(TaskContext);
  return (
    <div className="space-y-4 py-6">
      {tasks.map((task) => (
        <Task
          key={task.id}
          task={task}
          onDelete={onDelete}
          onToggle={onToggle}
        />
      ))}
    </div>
  );
};
export default TaskList;
