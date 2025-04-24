import React, { Component } from 'react';
import CardList from '../components/CardList';
import SearchBox from '../components/SearchBox';
import Scroll from '../components/Scroll';

class App extends Component {
  constructor() {
    super();
    this.state = {
      robots: [],
      searchfield: '',
    };
  }
  componentDidMount() {
    setTimeout(() => {
      fetch('https://jsonplaceholder.typicode.com/users')
        .then((response) => response.json())
        .then((users) => {
          this.setState({ robots: users });
        });
    }, 1000);
  }
  onSearchChange = (event) => {
    this.setState({ searchfield: event.target.value });
  };
  render() {
    const { robots, searchfield } = this.state;
    const filteredRobots = robots.filter((robot) => {
      return robot.name.toLowerCase().includes(searchfield.toLowerCase());
    });
    return !robots.length ? (
      <Loading />
    ) : (
      <div
        className="grid p-6 gap-6 size-full"
        style={{ gridTemplateRows: 'auto 1fr' }}
      >
        <div className="flex justify-between gap-4">
          <h1 className="uppercase text-3xl text-sky-700 font-bold">
            RoboFriends
          </h1>
          <SearchBox
            searchfield={searchfield}
            searchChange={this.onSearchChange}
          />
        </div>
        <Scroll height="100%">
          {!filteredRobots.length ? (
            <div className="p-4 text-center text-slate-600">
              Aucune results pour "{searchfield}"
            </div>
          ) : (
            <CardList robots={filteredRobots} />
          )}
        </Scroll>
      </div>
    );
  }
}

function Loading() {
  return (
    <div className="size-full grid place-items-center">
      <svg
        className="size-10 animate-spin text-slate-600"
        xmlns="http://www.w3.org/2000/svg"
        fill="none"
        viewBox="0 0 24 24"
        stroke-width="1.5"
        stroke="currentColor"
      >
        <path
          stroke-linecap="round"
          stroke-linejoin="round"
          d="M16.023 9.348h4.992v-.001M2.985 19.644v-4.992m0 0h4.992m-4.993 0 3.181 3.183a8.25 8.25 0 0 0 13.803-3.7M4.031 9.865a8.25 8.25 0 0 1 13.803-3.7l3.181 3.182m0-4.991v4.99"
        />
      </svg>
    </div>
  );
}

export default App;
