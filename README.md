# Wallet API

A simple Wallet API built with FastAPI to manage users, wallets, and transactions.  
The project allows fetching users with wallet balances, updating wallet amounts, and viewing transactions.  

---

## Features
- List all users along with their wallet balances  
- Add or update a user’s wallet amount  
- Fetch transactions for a specific user  
- API documentation available in Swagger UI (`/docs`)  

---

## Limitations
- Single wallet per user; no multi-wallet support  
- SQLite database – suitable only for small/local use  
- No authentication – anyone can access the APIs if server is public  
- Not designed for high scalability (e.g., 1 million users)  
- Basic error handling; can be improved for production  

---

## Tech Stack
- Python 3  
- FastAPI (Web framework)  
- SQLAlchemy (ORM)  
- SQLite (Database)  
- Uvicorn (ASGI server)  

---

## Getting Started
1. Clone the repository:
   ```bash
   git clone https://github.com/Nkaran02/wallet-api.git
   cd wallet-api
