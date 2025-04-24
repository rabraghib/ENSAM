import React, { useState } from 'react';
import { TaskContext } from '../context/TaskContext';

const TaskForm = ({ initialText, onSubmit }) => {
  const [text, setText] = useState(initialText);
  const handleSubmit = (e) => {
    e.preventDefault();
    if (!text.trim()) return;
    onSubmit(text);
    setText('');
  };
  return (
    <form
      onSubmit={handleSubmit}
      className="flex bg-white rounded-2xl px-4 py-2 border mb-2 gap-2"
    >
      <input
        type="text"
        className="grow outline-0"
        placeholder="Ajouter une tâche"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />
      <button
        type="submit"
        className="text-xs bg-sky-200 hover:bg-sky-300 font-medium px-4 py-1 rounded-2xl cursor-pointer"
      >
        {initialText ? 'Modifier' : 'Ajouter'}
      </button>
    </form>
  );
};
export default TaskForm;
