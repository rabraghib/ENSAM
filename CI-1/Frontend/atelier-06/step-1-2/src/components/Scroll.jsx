import React from 'react';
const Scroll = (props) => {
  return (
    <div
      className="overflow-hidden border-4 rounded-3xl border-sky-200"
      style={{ height: props.height || '800px' }}
    >
      <div className="overflow-y-auto size-full">{props.children}</div>
    </div>
  );
};
export default Scroll;
