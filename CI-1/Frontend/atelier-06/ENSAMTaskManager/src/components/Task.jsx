import React, { useContext, useState } from 'react';
import { TaskContext } from '../context/TaskContext';
import TaskForm from './TaskForm';
const Task = ({ task }) => {
  const [animation, setAnimation] = useState('creating-task');
  const { deleteTask, toggleTask, editTask } = useContext(TaskContext);
  const [editMode, setEditMode] = useState(false);
  const handleSubmit = (text) => {
    editTask(task.id, text);
    setEditMode(false);
  };

  const handleDelete = () => {
    setAnimation('deleting-task');
    setTimeout(() => {
      deleteTask(task.id);
      setAnimation('');
    }, 500);
  };

  return editMode ? (
    <TaskForm initialText={task.text} onSubmit={handleSubmit} />
  ) : (
    <div
      className={`flex gap-4 ${animation}  ${
        task.completed ? 'line-through' : ''
      }`}
    >
      <label className="grow text-lg">
        <input
          type="checkbox"
          checked={task.completed}
          onChange={() => toggleTask(task.id)}
        />
        <span className="ml-4">{task.text}</span>
      </label>
      <div className="space-x-2">
        <button onClick={handleDelete} className="delete-button">
          Supprimer
        </button>
        <button onClick={() => setEditMode(true)} className="edit-button">
          Modifier
        </button>
      </div>
    </div>
  );
};

export default Task;
