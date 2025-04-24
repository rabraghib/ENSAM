import React from 'react';

const Card = ({ name, email, id }) => {
  return (
    <div className="bg-sky-300 p-4 rounded-xl shadow-lg">
      <img
        alt="robots"
        className="h-40 max-w-full mx-auto"
        src={`https://robohash.org/${id}?size=200x200`}
      />
      <div className="mx-auto text-center mt-4">
        <h2 className="text-lg font-semibold">{name}</h2>
        <p className="text-slate-600">{email}</p>
      </div>
    </div>
  );
};
export default Card;
