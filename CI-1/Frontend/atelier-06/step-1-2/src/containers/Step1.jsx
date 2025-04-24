import React, { useState, useEffect, Component } from 'react';
import { FaTrash } from 'react-icons/fa';

function AppStep1() {
  const [nom, _] = useState('Rabyâ');
  const [prenom, __] = useState('RAGHIB');

  return (
    <div className="p-6">
      <h1>Voici ma première PAGE REACT</h1>

      <p>
        Me voilà {nom}, {prenom}
      </p>

      <br />
      <br />

      <HeureActuelle />

      <br />
      <br />

      <AfficheVoila nom={nom} prenom={prenom} />
      <AfficheVoilaClass nom={nom} prenom={prenom} />

      <br />
      <br />

      <Compteur />
      <br />
      <br />

      <FormNomAge />
      <br />
      <br />

      <ListActions />
    </div>
  );
}

function HeureActuelle() {
  const [heure, setHeure] = useState(new Date().toLocaleTimeString());

  useEffect(() => {
    const timer = setInterval(() => {
      setHeure(new Date().toLocaleTimeString());
    }, 1000);
    return () => clearInterval(timer);
  }, []);

  return <p>Heure actuelle: {heure}</p>;
}

function Compteur() {
  const [compteur, setCompteur] = useState(0);
  return (
    <div>
      <p>Compteur: {compteur}</p>
      <button onClick={() => setCompteur(compteur + 1)}>Incrémenter</button>
    </div>
  );
}

function AfficheVoila({ nom, prenom }) {
  return (
    <p>
      Me voilà {nom}, {prenom} (via props)
    </p>
  );
}

class AfficheVoilaClass extends Component {
  constructor(props) {
    super(props);
    this.state = {
      nom: props.nom,
      prenom: props.prenom,
    };
  }

  render() {
    return (
      <p>
        Me voilà {this.state.nom}, {this.state.prenom} (via class)
      </p>
    );
  }
}

function FormNomAge() {
  const [inputNom, setInputNom] = useState('');
  const [inputAge, setInputAge] = useState('');
  const [message, setMessage] = useState('');

  return (
    <from>
      <input
        placeholder="Nom"
        value={inputNom}
        onChange={(e) => setInputNom(e.target.value)}
      />
      <input
        placeholder="Âge"
        type="number"
        value={inputAge}
        onChange={(e) => setInputAge(e.target.value)}
      />
      <button
        type="button"
        onClick={() => setMessage(`Hello, ${inputNom} vous avez ${inputAge}`)}
      >
        Afficher message
      </button>
      <p>{message}</p>
    </from>
  );
}

function ListActions() {
  const [items, setItems] = useState(
    Array.from({ length: 10 }, (_, i) => `Item ${i + 1}`)
  );

  return (
    <div>
      <h3>Liste:</h3>
      <ul>
        {items.map((item, index) => (
          <li key={index}>
            {item}{' '}
            <button
              onClick={() => setItems(items.filter((_, i) => i !== index))}
            >
              <FaTrash />
            </button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default AppStep1;
