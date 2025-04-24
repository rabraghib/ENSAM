import React from 'react';
const SearchBox = ({ searchfield, searchChange }) => {
  return (
    <input
      type="search"
      value={searchfield}
      onChange={searchChange}
      placeholder="Search robots"
      className="py-2 px-4 border border-sky-500 bg-sky-50 rounded-xl"
    />
  );
};
export default SearchBox;
