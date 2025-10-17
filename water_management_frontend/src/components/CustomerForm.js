// src/components/CustomerForm.js

import React, { useState } from 'react';
import axios from 'axios';

const CustomerForm = ({ fetchCustomers, apiUrl }) => {
  const [customerName, setCustomerName] = useState('');
  const [customerPhone, setCustomerPhone] = useState('');
  const [customerEmail, setCustomerEmail] = useState('');
  const [customerAddress, setCustomerAddress] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await axios.post(`${apiUrl}/customers/`, {
        CustomerName: customerName,
        CustomerPhone: customerPhone,
        CustomerEmail: customerEmail,
        CustomerAddress: customerAddress,
      });
      // Clear form fields after submission
      setCustomerName('');
      setCustomerPhone('');
      setCustomerEmail('');
      setCustomerAddress('');
      // Refresh the customer list
      fetchCustomers();
    } catch (error) {
      console.error("Error creating customer:", error);
    }
  };

  return (
    <div className="customer-form">
      <h2>Add a New Customer</h2>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          value={customerName}
          onChange={(e) => setCustomerName(e.target.value)}
          placeholder="Customer Name"
          required
        />
        <input
          type="text"
          value={customerPhone}
          onChange={(e) => setCustomerPhone(e.target.value)}
          placeholder="Phone"
        />
        <input
          type="email"
          value={customerEmail}
          onChange={(e) => setCustomerEmail(e.target.value)}
          placeholder="Email"
        />
        <input
          type="text"
          value={customerAddress}
          onChange={(e) => setCustomerAddress(e.target.value)}
          placeholder="Address"
        />
        <button type="submit">Add Customer</button>
      </form>
    </div>
  );
};

export default CustomerForm;