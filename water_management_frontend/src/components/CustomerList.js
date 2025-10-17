// src/components/CustomerList.js

import React from 'react';

const CustomerList = ({ customers }) => {
  return (
    <div className="customer-list">
      <h2>Customer List</h2>
      <table>
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Phone</th>
            <th>Email</th>
            <th>Address</th>
            <th>Type</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          {customers.map((customer) => (
            <tr key={customer.CustomerID}>
              <td>{customer.CustomerID}</td>
              <td>{customer.CustomerName}</td>
              <td>{customer.CustomerPhone}</td>
              <td>{customer.CustomerEmail}</td>
              <td>{customer.CustomerAddress}</td>
              <td>{customer.CustomerType}</td>
              <td>{customer.Status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default CustomerList;