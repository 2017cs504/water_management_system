// src/App.js

import React, { useState, useEffect } from 'react';
import axios from 'axios';
import CustomerList from './components/CustomerList';
import CustomerForm from './components/CustomerForm';
import './App.css';

const API_URL = 'http://127.0.0.1:8000'; // Your FastAPI backend URL

function App() {
  const [customers, setCustomers] = useState([]);

  // Function to fetch customers from the API
  const fetchCustomers = async () => {
    try {
      const response = await axios.get(`${API_URL}/customers/`);
      setCustomers(response.data);
    } catch (error) {
      console.error("Error fetching customers:", error);
    }
  };

  // useEffect hook to fetch customers when the component mounts
  useEffect(() => {
    fetchCustomers();
  }, []);

  return (
    <div className="App">
      <header className="App-header">
        <h1>Water Management System</h1>
      </header>
      <main>
        <CustomerForm fetchCustomers={fetchCustomers} apiUrl={API_URL} />
        <CustomerList customers={customers} />
      </main>
    </div>
  );
}

export default App;