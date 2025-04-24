import React from 'react';
import Card from './Card';
const CardList = ({ robots }) => {
  return (
    <div
      className="grid gap-4 p-4"
      style={{
        gridTemplateColumns: 'repeat(auto-fill, minmax(200px, 1fr))',
        gridAutoRows: 'minmax(100px, auto)',
      }}
    >
      {robots.map((user, i) => {
        return (
          <Card
            key={i}
            id={robots[i].id}
            name={robots[i].name}
            email={robots[i].email}
          />
        );
      })}
    </div>
  );
};
export default CardList;
