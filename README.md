# 🏠 Finished At Home

### A Shared Household Shopping Application for Families

**Finished at Home** is a mobile application that helps families manage household supplies and shopping together.

Have you ever gone to the kitchen to prepare food and discovered that the cooking oil, salt, sugar, or milk has finished? Or has someone gone shopping only to discover that they forgot some important household items?

Finished at Home solves this problem by giving every member of a household a shared shopping list.

Whenever someone notices that an item has finished or is almost finished, they can report it using the application. The item automatically appears on the family's shared shopping list. The person responsible for shopping can then see everything that needs to be purchased, mark items as bought, and record how much was spent.

**The main goal is simple: Nobody should have to guess what the household needs to buy.**

---

# 📖 Table of Contents

1. [About the Project](#about-the-project)
2. [The Problem We Are Solving](#the-problem-we-are-solving)
3. [How the Application Works](#how-the-application-works)
4. [Application Users and Roles](#application-users-and-roles)
5. [Main Features](#main-features)
6. [Technologies Used](#technologies-used)
7. [Software to Install](#software-to-install)
8. [Computer Requirements](#computer-requirements)
9. [Project Architecture](#project-architecture)
10. [Project Folder Structure](#project-folder-structure)
11. [Database Design](#database-design)
12. [Backend Installation](#backend-installation)
13. [MongoDB Installation and Configuration](#mongodb-installation-and-configuration)
14. [Frontend Installation](#frontend-installation)
15. [Environment Variables](#environment-variables)
16. [API Endpoints](#api-endpoints)
17. [How the Different Parts Communicate](#how-the-different-parts-communicate)
18. [Application Security](#application-security)
19. [Testing](#testing)
20. [Development Roadmap](#development-roadmap)
21. [Deployment](#deployment)
22. [Common Problems and Solutions](#common-problems-and-solutions)
23. [Important Development Rules](#important-development-rules)
24. [Useful Learning Resources](#useful-learning-resources)

---

<a id="about-the-project"></a>

# 1. 📱 About the Project

Finished at Home is a shared household shopping application created to help families organize their household shopping activities.

The application allows family members to communicate their household shopping needs without having to call, text, or remind one another repeatedly.

For example:

Imagine a family consisting of:

- A father.
- A mother.
- Two children.

The family uses Finished at Home to manage its household supplies.

One morning, a child discovers that the milk has finished. Instead of calling their parents, they open Finished at Home and report that the milk is finished.

The mother opens the application later and sees milk on the family's shopping list.

When she goes shopping, she purchases the milk, enters the amount paid, and marks it as bought.

The purchase is saved in the application's history.

This is how Finished at Home makes household shopping easier.

## Project Objectives

The application aims to:

- Reduce forgotten household purchases.
- Make communication between household members easier.
- Provide one shared shopping list for an entire household.
- Allow family members to report finished or nearly finished items.
- Help the person responsible for shopping organize purchases.
- Maintain records of previous purchases.
- Help families understand their household shopping expenses.

## Target Users

The application is designed primarily for Cameroonian families and households.

However, the application should not be restricted to Cameroon. It should be designed so that households in other countries can also use it.

Prices will initially be recorded in FCFA.

---

<a id="the-problem-we-are-solving"></a>

# 2. 🎯 The Problem We Are Solving

Many families experience problems when managing household supplies.

Some common situations include:

1. Someone notices that cooking oil has finished but forgets to inform the person responsible for shopping.
2. Someone remembers that rice is needed, but the person shopping has already left home.
3. Two family members separately report the same item.
4. The person shopping forgets some items because there is no organized shopping list.
5. Families find it difficult to remember how much they spent on previous shopping trips.
6. Household members do not know which supplies are almost finished.

These problems can lead to unnecessary expenses, wasted time, and disagreements.

## Our Solution

Finished at Home provides a single shared platform where household members can report their shopping needs.

Instead of relying on memory or verbal communication, everyone uses the same shopping list.

The application automatically organizes the reported items and keeps records of completed purchases.

---

<a id="how-the-application-works"></a>

# 3. 🔄 How the Application Works

The application follows a simple process.

## Step 1: Create an Account

A user downloads the application and creates an account.

The user provides the required registration information and logs in.

## Step 2: Create or Join a Household

After logging in, the user can either:

- Create a new household.
- Join an existing household using an invitation code.

The person who creates the household becomes its Parent or owner.

The household creator can invite other family members.

## Step 3: Report Household Items

Whenever a household member notices that something is running low or has finished, they open the application.

They select the item and choose one of the following options:

- **Almost Finished:** The item is still available, but it is running low.
- **Finished:** The item is no longer available and needs to be purchased.

The application records who reported the item and when it was reported.

## Step 4: View the Shared Shopping List

All household members can access the same shopping list.

For example:

| Item        | Status          |
| ----------- | --------------- |
| Rice        | Finished        |
| Milk        | Almost Finished |
| Cooking Oil | Finished        |
| Sugar       | Almost Finished |
| Salt        | Finished        |

If several family members report the same item, it should appear only once in the active shopping list.

However, the application should preserve the individual reports and their timestamps.

## Step 5: Go Shopping

The Parent responsible for shopping opens Shopping Mode.

They can see all the items that need to be purchased.

After purchasing an item, they:

1. Select the item.
2. Mark it as bought.
3. Enter its price.
4. Enter its quantity where applicable.
5. Confirm the purchase.

## Step 6: View Purchase History

Every completed purchase is recorded.

The household can later view previous purchases and the amounts spent.

This allows the family to understand its shopping activities over time.

---

<a id="application-users-and-roles"></a>

# 4. 👨‍👩‍👧 Application Users and Roles

The application has two main household roles.

## 4.1 Parent

A Parent is responsible for managing the household.

A Parent can:

- View the household shopping list.
- Report finished items.
- Report almost-finished items.
- View who reported an item.
- View reporting dates.
- Add household items.
- Edit household items.
- Mark items as permanent.
- Invite other household members.
- Manage household membership.
- Enter purchase prices.
- Mark items as bought.
- View purchase history.
- Manage household settings.

The person who creates a household automatically becomes its first Parent.

The proposed design allows multiple Parents.

## 4.2 Child

A Child is a regular household member.

A Child can:

- View the shared shopping list.
- Report finished items.
- Report almost-finished items.
- See who reported an item.
- See when an item was reported.
- View purchase history in read-only mode.

A Child cannot manage household settings, add or edit household items, or mark items as bought under the proposed permission model.

## Permission Table

| Activity                     | Parent | Child     |
| ---------------------------- | ------ | --------- |
| View shopping list           | Yes    | Yes       |
| Report finished items        | Yes    | Yes       |
| Report almost-finished items | Yes    | Yes       |
| Add household items          | Yes    | No        |
| Edit household items         | Yes    | No        |
| Manage permanent items       | Yes    | No        |
| Invite members               | Yes    | No        |
| Mark items as bought         | Yes    | No        |
| Record purchase prices       | Yes    | No        |
| View purchase history        | Yes    | Read-only |
| Manage household             | Yes    | No        |

**Important:** These permissions represent the proposed design. The development team should confirm them before implementation.

---

<a id="main-features"></a>

# 5. ✨ Main Features

The following features define the first version of Finished at Home.

## 5.1 Authentication

Users must be able to:

- Register an account.
- Log in.
- Log out.
- Maintain an authenticated session.
- Access their household information securely.

Passwords must be stored securely using password hashing.

## 5.2 Household Management

Users should be able to:

- Create a household.
- Give the household a name.
- Generate an invitation code.
- Join a household using an invitation code.
- View household members.
- Manage household membership.

A user may belong to more than one household.

## 5.3 Household Items

Parents should be able to create and manage the household's item catalogue.

Examples:

- Rice.
- Beans.
- Sugar.
- Salt.
- Milk.
- Cooking oil.
- Soap.
- Toothpaste.
- Detergent.
- Toilet paper.

Each item should have information such as its name, household, permanent status, and optional usual price.

## 5.4 Finished and Almost-Finished Reports

Household members can report the condition of an item.

There are two main statuses:

**FINISHED**

The item is completely finished and needs to be purchased.

**ALMOST_FINISHED**

The item is still available but is running low.

Each report must record:

- The item.
- The household.
- The person who reported it.
- The report status.
- The date and time.

## 5.5 Shared Shopping List

The shopping list is shared by everyone in the household.

It should:

- Display all active shopping needs.
- Prevent duplicate visible entries.
- Show the current status of each item.
- Show who reported an item.
- Show when it was reported.
- Retain unpurchased items for the next shopping trip.

## 5.6 Permanent Items

Some household items are purchased regularly.

For example:

- Salt.
- Sugar.
- Rice.
- Cooking oil.
- Soap.

Parents can mark these items as permanent.

Permanent items should automatically appear in each new shopping cycle without creating duplicate active entries.

## 5.7 Shopping Mode

Shopping Mode is designed for the person responsible for purchasing household items.

It should provide a simple interface for:

- Viewing the shopping list.
- Selecting purchased items.
- Entering prices.
- Recording quantities.
- Confirming purchases.

## 5.8 Purchase History

The application must save every completed purchase.

Purchase records should include:

- Item name.
- Quantity purchased.
- Price paid in FCFA.
- Purchase date.
- Person who recorded the purchase.
- Related household.

## 5.9 Future Features

These features are planned enhancements and should not delay the first working version.

- Offline shopping list access.
- Automatic synchronization when internet connectivity returns.
- Real-time updates between family members.
- Estimated dates when household supplies may finish.
- Estimated monthly shopping budget.
- WhatsApp and SMS shopping-list sharing.
- Household shopping reports.

---

<a id="technologies-used"></a>

# 6. 🛠️ Technologies Used

The application has three main technical parts.

1. Frontend: React Native.
2. Backend: Python.
3. Database: MongoDB.

Each part has a different responsibility.

## 6.1 React Native – Frontend

React Native is the technology used to build the mobile application.

It controls everything users see and interact with.

For example:

- Login screens.
- Registration screens.
- Household dashboard.
- Shopping list.
- Item reporting screens.
- Shopping Mode.
- Purchase history.
- Profile screens.

We will use **Expo** to make React Native development and testing easier.

We will also use TypeScript to reduce programming errors and make the application easier to maintain.

## 6.2 Python – Backend

Python will handle the application's logic.

The backend is responsible for:

- Creating accounts.
- Authenticating users.
- Creating households.
- Managing household members.
- Checking user permissions.
- Creating and updating shopping requests.
- Preventing duplicate shopping-list entries.
- Recording purchases.
- Calculating optional shopping estimates.
- Communicating with MongoDB.

We will use **FastAPI** as the Python backend framework.

FastAPI allows us to create API endpoints that the React Native application can communicate with.

## 6.3 MongoDB – Database

MongoDB is where the application's information will be stored.

It will store:

- User accounts.
- Households.
- Household memberships.
- Household items.
- Shopping requests.
- Purchase records.
- Shopping cycles.
- Report history.

MongoDB stores information in documents rather than traditional relational database rows.

For this project, we will use PyMongo to communicate with MongoDB from Python.

## 6.4 Other Tools

| Tool                 | Purpose                                                               |
| -------------------- | --------------------------------------------------------------------- |
| Git                  | Tracks changes to project files.                                      |
| GitHub               | Stores the project's source code online.                              |
| VS Code              | Used to write and edit code.                                          |
| Postman / Hoppscotch | Used to test backend APIs.                                            |
| MongoDB Compass      | Provides a visual interface for MongoDB.                              |
| Android Studio       | Provides Android emulators and Android development tools.             |
| Expo Go              | Allows developers to test the mobile application on a physical phone. |

---

<a id="software-to-install"></a>

# 7. 💻 Software to Install

Before writing code, every developer should prepare their computer.

The following instructions are primarily for Windows users.

## 7.1 Visual Studio Code

**What is it?**

Visual Studio Code is a program used to write and edit source code.

It will be our main development environment.

Download:

https://code.visualstudio.com/

After downloading:

1. Open the installer.
2. Follow the installation instructions.
3. Allow the installer to add VS Code to the system PATH.
4. Finish the installation.
5. Open VS Code.

### Recommended VS Code Extensions

Install these extensions from the Extensions section in VS Code:

| Extension           | Purpose                                       |
| ------------------- | --------------------------------------------- |
| Python              | Python language support.                      |
| Pylance             | Python code intelligence and error detection. |
| Python Debugger     | Helps debug Python programs.                  |
| Ruff                | Python formatting and linting.                |
| ESLint              | Detects JavaScript and TypeScript problems.   |
| Prettier            | Formats frontend code.                        |
| React Native Tools  | Helps with React Native development.          |
| MongoDB for VS Code | Allows MongoDB connections inside VS Code.    |
| GitLens             | Helps understand Git history.                 |

These extensions are helpful but are not all mandatory.

## 7.2 Python

Python is required for the backend.

Download Python:

https://www.python.org/downloads/

Recommended version: Python 3.11 or newer.

During installation, make sure Python is available from the command line.

Open PowerShell and run:

```powershell
python --version
```

You should see the installed Python version.

Also check pip:

```powershell
python -m pip --version
```

Pip is Python's package installer. It allows us to install libraries required by the backend.

## 7.3 Node.js

Node.js is required for React Native and Expo development.

Download:

https://nodejs.org/

Install the current LTS version.

After installation, open PowerShell:

```powershell
node --version
```

Then:

```powershell
npm --version
```

Node.js runs JavaScript development tools, while npm installs packages required by the mobile application.

## 7.4 Git

Git helps the development team work together.

It allows us to:

- Track code changes.
- Create branches.
- Combine team members' work.
- Restore previous versions.
- Collaborate through GitHub.

Download:

https://git-scm.com/downloads

Verify installation:

```powershell
git --version
```

## 7.5 MongoDB

MongoDB is our database.

We can use either:

- MongoDB Atlas: a cloud-hosted MongoDB database.
- MongoDB Community Server: a database installed directly on a computer.

For a student team, MongoDB Atlas is a convenient option because team members can connect to the same development database without installing a database server on every computer.

MongoDB Atlas:

https://www.mongodb.com/products/platform/atlas-database

MongoDB Community Server:

https://www.mongodb.com/try/download/community

MongoDB Compass:

https://www.mongodb.com/products/tools/compass

**Important distinction:**

MongoDB Community Server is the database server itself.

MongoDB Compass is a graphical application used to view and manage database information.

Compass does not replace MongoDB Server.

## 7.6 Android Studio

Android Studio provides tools for developing and testing Android applications.

Download:

https://developer.android.com/studio

Install Android Studio and open its SDK Manager.

Install the Android SDK and the required Android SDK Platform Tools.

You can also create an Android emulator through Device Manager.

An emulator is a virtual Android phone that runs on your computer.

### Do We Always Need Android Studio?

No.

If you are testing using a physical Android phone with Expo Go, you can begin without configuring a complete Android emulator.

However, Android Studio is recommended for the team because it will be useful when testing and building standalone Android applications.

For native Android development, install a compatible JDK. React Native's current environment guide recommends JDK 17.

---

<a id="computer-requirements"></a>

# 8. 🖥️ Computer Requirements

The following are practical development recommendations, not strict minimum requirements from the technology providers.

| Component        | Recommended                       |
| ---------------- | --------------------------------- |
| Operating system | Windows 10/11 64-bit              |
| RAM              | 8 GB minimum; 16 GB recommended   |
| Storage          | At least 20 GB free               |
| Processor        | Modern Intel or AMD processor     |
| Internet         | Stable internet connection        |
| Mobile testing   | Android phone or Android emulator |

A computer with 16 GB RAM is preferable because VS Code, Android Studio, an emulator, a browser and the backend may run simultaneously.

---

<a id="project-architecture"></a>

# 9. 🏗️ Project Architecture

The application uses a client-server architecture.

This means the mobile application does not communicate directly with MongoDB.

Instead, the Python backend sits between the frontend and database.

### Architecture

```text
             HOUSEHOLD MEMBERS
                     |
                     |
                     v
          REACT NATIVE MOBILE APP
                     |
                     |
              HTTP / HTTPS
                     |
                     v
              PYTHON BACKEND
                  FASTAPI
                     |
          ------------------------
          |          |           |
          v          v           v
        AUTH      HOUSEHOLD    SHOPPING
       MODULE      MODULE      MODULE
          |          |           |
          ------------------------
                     |
                     v
                  PYMONGO
                     |
                     v
                  MONGODB
                     |
          ------------------------
          |          |           |
          v          v           v
         USERS   HOUSEHOLDS    ITEMS
                     |
                     v
                  REQUESTS
                     |
                     v
                  PURCHASES
```

### How It Works

Imagine a user reports that rice has finished.

1. The user opens the React Native application.
2. The user selects rice and taps Finished.
3. React Native sends a request to the Python backend.
4. FastAPI receives the request.
5. The backend verifies that the user is authenticated.
6. The backend checks that the user belongs to the household.
7. The backend checks whether an active request for rice already exists.
8. The backend creates or updates the request in MongoDB.
9. MongoDB saves the information.
10. The backend sends a response to React Native.
11. React Native updates the shopping list.

The frontend is responsible for displaying information.

The backend is responsible for deciding whether an action is allowed.

MongoDB is responsible for storing information.

---

<a id="project-folder-structure"></a>

# 10. 📂 Project Folder Structure

We will keep the frontend and backend in separate folders.

Recommended repository structure:

```text
finished-at-home/
│
├── README.md
│
├── .gitignore
│
├── backend/
│   │
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── dependencies.py
│   │   │
│   │   ├── database/
│   │   │   ├── connection.py
│   │   │   └── indexes.py
│   │   │
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── household.py
│   │   │   ├── membership.py
│   │   │   ├── item.py
│   │   │   ├── request.py
│   │   │   ├── purchase.py
│   │   │   └── shopping_cycle.py
│   │   │
│   │   ├── schemas/
│   │   │   ├── auth.py
│   │   │   ├── household.py
│   │   │   ├── item.py
│   │   │   ├── request.py
│   │   │   └── purchase.py
│   │   │
│   │   ├── routers/
│   │   │   ├── auth.py
│   │   │   ├── households.py
│   │   │   ├── members.py
│   │   │   ├── items.py
│   │   │   ├── requests.py
│   │   │   └── purchases.py
│   │   │
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   ├── household_service.py
│   │   │   ├── item_service.py
│   │   │   ├── request_service.py
│   │   │   └── purchase_service.py
│   │   │
│   │   └── utils/
│   │       └── helpers.py
│   │
│   ├── tests/
│   │   ├── test_auth.py
│   │   ├── test_households.py
│   │   ├── test_items.py
│   │   ├── test_requests.py
│   │   └── test_purchases.py
│   │
│   ├── .env
│   ├── .env.example
│   ├── requirements.txt
│   └── .gitignore
│
└── frontend/
    │
    ├── app/
    │   ├── (auth)/
    │   ├── (tabs)/
    │   ├── households/
    │   ├── shopping/
    │   ├── purchases/
    │   └── _layout.tsx
    │
    ├── components/
    ├── constants/
    ├── hooks/
    ├── services/
    ├── types/
    ├── utils/
    ├── assets/
    ├── app.json
    ├── package.json
    └── tsconfig.json
```

### Explanation of Important Folders

**backend/app/routers/**

Contains the API endpoints. For example, the authentication router handles registration and login requests.

**backend/app/models/**

Contains the definitions and database-related structures for the MongoDB documents.

**backend/app/schemas/**

Contains the structures used to validate information received from the frontend.

**backend/app/services/**

Contains the actual application logic.

For example, the request service handles reporting items and merging duplicate requests.

**backend/app/database/**

Contains MongoDB connection configuration and database indexes.

**frontend/app/**

Contains the different screens and navigation routes of the mobile application.

**frontend/components/**

Contains reusable UI components such as buttons, cards, input fields and shopping-list items.

**frontend/services/**

Contains functions responsible for communicating with the backend API.

**frontend/types/**

Contains TypeScript types and interfaces.

---

<a id="database-design"></a>

# 11. 🗄️ Database Design – MongoDB

We will use MongoDB instead of PostgreSQL.

MongoDB stores data in collections. Each collection contains documents.

A collection is similar to a table in a traditional relational database, while a document is similar to a row, but MongoDB documents can contain nested objects and arrays.

Our database will contain the following collections.

## 11.1 users

Stores registered users.

Example:

```json
{
  "_id": "ObjectId",
  "fullName": "John Doe",
  "email": "john@example.com",
  "passwordHash": "hashed_password",
  "createdAt": "2026-12-26T10:00:00Z",
  "updatedAt": "2026-12-26T10:00:00Z"
}
```

Important fields:

- `_id`: Unique user identifier.
- `fullName`: User's full name.
- `email`: User's email address.
- `passwordHash`: Securely hashed password.
- `createdAt`: Account creation date.
- `updatedAt`: Last update date.

Passwords must never be stored as plain text.

## 11.2 households

Stores household information.

```json
{
  "_id": "ObjectId",
  "name": "The Doe Family",
  "createdBy": "ObjectId",
  "inviteCodeHash": "hashed_invitation_code",
  "createdAt": "2026-12-26T10:00:00Z",
  "updatedAt": "2026-12-26T10:00:00Z"
}
```

## 11.3 memberships

Connects users to households.

A user can belong to multiple households.

```json
{
  "_id": "ObjectId",
  "userId": "ObjectId",
  "householdId": "ObjectId",
  "role": "parent",
  "status": "active",
  "joinedAt": "2026-12-26T10:00:00Z"
}
```

Possible roles:

- `parent`
- `child`

Possible membership statuses:

- `active`
- `removed`

We should enforce a unique combination of user and household so that the same person cannot join the same household twice.

## 11.4 items

Stores household items.

```json
{
  "_id": "ObjectId",
  "householdId": "ObjectId",
  "name": "Rice",
  "normalizedName": "rice",
  "isPermanent": true,
  "usualPriceFcfa": 5000,
  "active": true,
  "createdAt": "2026-12-26T10:00:00Z"
}
```

`normalizedName` helps identify duplicate item names.

For example:

- Rice
- rice
- RICE

These should be treated as the same item for duplicate detection.

## 11.5 requests

Stores household shopping requests.

```json
{
  "_id": "ObjectId",
  "householdId": "ObjectId",
  "itemId": "ObjectId",
  "status": "finished",
  "reportEvents": [
    {
      "reportedBy": "ObjectId",
      "status": "finished",
      "reportedAt": "2026-12-26T10:00:00Z"
    }
  ],
  "createdAt": "2026-12-26T10:00:00Z",
  "updatedAt": "2026-12-26T10:00:00Z",
  "resolvedAt": null,
  "shoppingCycleId": "ObjectId"
}
```

Possible statuses:

- `almost_finished`
- `finished`
- `bought`

The `reportEvents` array preserves individual reports even when multiple members report the same item.

Only one active visible request should exist for a household item in a shopping cycle.

## 11.6 purchases

Stores completed purchases.

```json
{
  "_id": "ObjectId",
  "householdId": "ObjectId",
  "itemId": "ObjectId",
  "requestId": "ObjectId",
  "quantity": 1,
  "priceFcfa": 2500,
  "boughtAt": "2026-12-26T12:00:00Z",
  "recordedBy": "ObjectId"
}
```

Prices should be stored as integers in FCFA to avoid floating-point calculation errors.

## 11.7 shopping_cycles

Stores shopping-cycle information.

```json
{
  "_id": "ObjectId",
  "householdId": "ObjectId",
  "startedAt": "2026-12-26T00:00:00Z",
  "closedAt": null,
  "status": "active"
}
```

A shopping cycle helps the application determine which shopping requests belong to the current shopping period.

## Important Database Rules

1. Every item must belong to a household.
2. Every shopping request must belong to a household.
3. A user must be a member of the household before accessing its private information.
4. A request must reference an item belonging to the same household.
5. Duplicate active requests must be prevented.
6. Purchase records must not be deleted when an item is marked as bought.
7. Every purchase must preserve the person who recorded it.
8. All important dates should be stored in UTC.
9. Prices must be non-negative integers.
10. Database indexes should be created for frequently searched fields.

### Recommended MongoDB Indexes

| Collection  | Index                                                  |
| ----------- | ------------------------------------------------------ |
| users       | Unique email                                           |
| households  | Unique invitation-code hash                            |
| memberships | Unique userId + householdId                            |
| items       | householdId + normalizedName                           |
| requests    | householdId + itemId + shoppingCycleId + active status |
| purchases   | householdId + boughtAt                                 |

For duplicate active requests, use a suitable unique partial index or another atomic strategy that enforces one active request per item and shopping cycle.

**Important:** MongoDB supports transactions, but transactions require a deployment that supports them, such as a replica set or a suitable Atlas cluster. Do not assume that every standalone local MongoDB setup supports multi-document transactions.

---

<a id="backend-installation"></a>

# 12. 🐍 Backend Installation and Setup

We will use Python and FastAPI.

## Step 1: Open the Project Folder

Open VS Code.

Create a folder named:

```text
finished-at-home
```

Inside it, create:

```text
backend
```

Open the backend folder in your terminal.

## Step 2: Create a Python Virtual Environment

A virtual environment creates an isolated space for the backend's Python packages.

This prevents the packages used by this project from interfering with other Python projects on your computer.

Run:

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell prevents activation, use this command for the current terminal session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again:

```powershell
.\venv\Scripts\Activate.ps1
```

When activated, you should see `(venv)` before your terminal prompt.

## Step 3: Upgrade pip

```powershell
python -m pip install --upgrade pip
```

## Step 4: Install Backend Dependencies

Create a file named:

```text
requirements.txt
```

Add:

```txt
fastapi[standard]
pymongo
pydantic-settings
email-validator
pwdlib[argon2]
PyJWT[crypto]
python-multipart
pytest
pytest-asyncio
httpx
ruff
```

Install everything:

```powershell
pip install -r requirements.txt
```

### What Are These Packages?

| Package           | Purpose                                         |
| ----------------- | ----------------------------------------------- |
| FastAPI           | Creates the backend API.                        |
| PyMongo           | Connects Python to MongoDB.                     |
| Pydantic Settings | Reads configuration from environment variables. |
| Email Validator   | Validates email addresses.                      |
| pwdlib[argon2]    | Securely hashes passwords.                      |
| PyJWT             | Creates and verifies JWT authentication tokens. |
| python-multipart  | Handles form and file uploads if needed.        |
| pytest            | Runs automated tests.                           |
| pytest-asyncio    | Tests asynchronous Python functions.            |
| httpx             | Helps test API requests.                        |
| Ruff              | Checks and formats Python code.                 |

We will use PyMongo's asynchronous client for database operations where appropriate.

## Step 5: Create the Backend Entry File

Create:

```text
app/main.py
```

This will be the main entry point of the FastAPI application.

The application will eventually register all routers and initialize database connections.

## Step 6: Start the Backend

When the basic FastAPI application is ready, run:

```powershell
fastapi dev app/main.py
```

The backend should become available locally.

Open:

```text
http://127.0.0.1:8000
```

FastAPI provides interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

This documentation allows developers to test API endpoints directly from a browser.

---

<a id="mongodb-installation-and-configuration"></a>

# 13. 🍃 MongoDB Installation and Configuration

There are two ways to use MongoDB.

## Option A: MongoDB Atlas (Recommended for Team Collaboration)

MongoDB Atlas hosts the database online.

This means every authorized developer can connect to the same development database.

### Step 1: Create an Account

Visit:

https://www.mongodb.com/products/platform/atlas-database

Create an account.

### Step 2: Create a Cluster

Follow the dashboard instructions to create a database deployment.

Choose a suitable development configuration.

Check the current pricing and free-tier limits before selecting a plan.

### Step 3: Create a Database User

Create a database username and password.

These credentials are used by the backend to access the database.

Do not use your MongoDB account password as the application's database password.

### Step 4: Configure Network Access

Allow your development computer's IP address to access the database.

For team collaboration, add each developer's required IP address.

Avoid allowing access from every IP address in production.

### Step 5: Get the Connection String

Choose the connection option for your application.

MongoDB will provide a connection string similar to:

```text
mongodb+srv://username:password@cluster.example.mongodb.net/
```

Replace the username and password with your database credentials.

Keep the connection string private.

### Step 6: Create the Database

Our database will be named:

```text
finished_at_home
```

The collections will be created when the backend initializes them or inserts documents.

## Option B: Install MongoDB Locally

If you want MongoDB to run directly on your computer:

1. Download MongoDB Community Server.
2. Install it using the Windows installer.
3. Configure MongoDB as a Windows service.
4. Install MongoDB Compass.
5. Open Compass.
6. Connect using:

```text
mongodb://localhost:27017
```

The local database is useful for development and learning.

However, other team members will not automatically have access to your local database.

---

<a id="frontend-installation"></a>

# 14. 📲 Frontend Installation and Setup

We will use React Native with Expo and TypeScript.

## Step 1: Open the Main Project Folder

Open a new terminal.

Navigate to:

```powershell
cd finished-at-home
```

## Step 2: Create the React Native Project

Run:

```powershell
npx create-expo-app@latest frontend
```

Choose the default TypeScript-enabled Expo template.

Then navigate into the frontend:

```powershell
cd frontend
```

## Step 3: Install Dependencies

Install Axios:

```powershell
npm install axios
```

Axios will be used to communicate with the Python backend.

Install Expo Secure Store:

```powershell
npx expo install expo-secure-store
```

Secure Store will help us store authentication tokens securely on the device.

Install the networking and optional offline-storage packages:

```powershell
npx expo install @react-native-community/netinfo @react-native-async-storage/async-storage
```

NetInfo detects network connectivity.

AsyncStorage can store non-sensitive application data, such as cached shopping-list information.

Do not use AsyncStorage to store authentication secrets when secure storage is available.

## Step 4: Understand the Important Packages

| Package           | Purpose                                     |
| ----------------- | ------------------------------------------- |
| Expo              | Simplifies React Native development.        |
| TypeScript        | Adds type checking.                         |
| Axios             | Sends API requests to the backend.          |
| Expo Secure Store | Securely stores authentication credentials. |
| NetInfo           | Detects internet connectivity.              |
| AsyncStorage      | Stores non-sensitive local information.     |
| Expo Router       | Handles application navigation and routes.  |

The default Expo template may already include Expo Router and other navigation dependencies. Check `package.json` before installing packages again.

## Step 5: Start the Mobile Application

Run:

```powershell
npx expo start
```

Expo will display a QR code.

You can:

- Scan the QR code using Expo Go on a compatible Android phone.
- Press the appropriate shortcut to open an available emulator.
- Use the development tools provided by Expo.

Install Expo Go on your Android phone from Google Play.

## Step 6: Connect the Mobile App to the Backend

The mobile application must know the address of the backend.

Do not use `localhost` blindly when testing on a physical phone.

Use the appropriate address:

| Testing environment                   | Backend address                    |
| ------------------------------------- | ---------------------------------- |
| Backend and API test on same computer | `http://127.0.0.1:8000`            |
| Android emulator                      | `http://10.0.2.2:8000`             |
| Physical Android phone                | `http://YOUR_COMPUTER_LAN_IP:8000` |

For a physical phone:

1. Connect your phone and computer to the same Wi-Fi network.
2. Find your computer's local IP address.
3. Start FastAPI with:

```powershell
fastapi dev app/main.py --host 0.0.0.0
```

4. Configure the frontend to use your computer's local IP address.

For example:

```text
http://192.168.1.10:8000
```

Replace the example address with your actual local IP.

Your firewall must also allow the connection.

---

<a id="environment-variables"></a>

# 15. 🔐 Environment Variables

Environment variables are used to store configuration and sensitive information.

They prevent developers from writing private credentials directly inside the source code.

## Backend Environment File

Inside the backend folder, create:

```text
.env
```

Example:

```env
APP_NAME=Finished at Home
ENVIRONMENT=development

MONGODB_URI=mongodb+srv://username:password@cluster.example.mongodb.net/

DATABASE_NAME=finished_at_home

JWT_SECRET=replace_with_a_long_random_secret
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Use your actual MongoDB connection string.

Generate a strong random JWT secret.

Never share real secrets publicly.

## Environment Example File

Create another file:

```text
.env.example
```

Add the same variable names but use placeholder values.

This file can be committed to GitHub because it does not contain real credentials.

## Frontend Environment File

Inside the frontend folder, create:

```text
.env
```

Example:

```env
EXPO_PUBLIC_API_URL=http://192.168.1.10:8000/api/v1
```

Replace the IP address according to the testing environment.

Remember that Expo public environment variables are visible in the application bundle. Never put database passwords, JWT signing secrets or private API keys in frontend environment variables.

---

<a id="api-endpoints"></a>

# 16. 🌐 API Endpoints

The frontend and backend will communicate using REST APIs.

All endpoints should use the prefix:

```text
/api/v1
```

The following is the proposed endpoint structure.

## Authentication

| Method | Endpoint         | Description                                                 |
| ------ | ---------------- | ----------------------------------------------------------- |
| POST   | `/auth/register` | Register a user.                                            |
| POST   | `/auth/login`    | Log in.                                                     |
| GET    | `/auth/me`       | Get current user information.                               |
| POST   | `/auth/refresh`  | Refresh an authentication token, if implemented.            |
| POST   | `/auth/logout`   | Log out and invalidate the refresh session, if implemented. |

## Households

| Method | Endpoint                   | Description                            |
| ------ | -------------------------- | -------------------------------------- |
| POST   | `/households`              | Create a household.                    |
| GET    | `/households`              | Get the user's households.             |
| GET    | `/households/{id}`         | Get household details.                 |
| POST   | `/households/join`         | Join using an invitation code.         |
| GET    | `/households/{id}/members` | Get household members.                 |
| POST   | `/households/{id}/invite`  | Generate or rotate an invitation code. |

## Household Items

| Method | Endpoint                 | Description                   |
| ------ | ------------------------ | ----------------------------- |
| POST   | `/households/{id}/items` | Add an item.                  |
| GET    | `/households/{id}/items` | Get household items.          |
| PATCH  | `/items/{id}`            | Update an item.               |
| DELETE | `/items/{id}`            | Deactivate or remove an item. |

## Shopping Requests

| Method | Endpoint                | Description                            |
| ------ | ----------------------- | -------------------------------------- |
| POST   | `/requests`             | Report an item.                        |
| GET    | `/households/{id}/list` | Get the shared shopping list.          |
| GET    | `/requests/{id}`        | Get request details.                   |
| PATCH  | `/requests/{id}`        | Update request status where permitted. |

## Purchases

| Method | Endpoint                     | Description                                |
| ------ | ---------------------------- | ------------------------------------------ |
| POST   | `/requests/{id}/purchase`    | Record a purchase and resolve the request. |
| GET    | `/households/{id}/purchases` | Get purchase history.                      |
| GET    | `/households/{id}/report`    | Get household spending reports.            |

## Example: Reporting an Item

The frontend sends:

```http
POST /api/v1/requests
```

Example JSON:

```json
{
  "householdId": "HOUSEHOLD_ID",
  "itemId": "ITEM_ID",
  "status": "finished"
}
```

The backend should:

1. Authenticate the user.
2. Confirm household membership.
3. Confirm that the item belongs to the household.
4. Check whether an active request already exists.
5. Create or update the request.
6. Preserve the report history.
7. Return the updated shopping-list entry.

The endpoint should also support an idempotency key so that repeated requests caused by retries or repeated taps do not create duplicate entries.

## Example: Recording a Purchase

The frontend sends:

```http
POST /api/v1/requests/REQUEST_ID/purchase
```

Example JSON:

```json
{
  "quantity": 1,
  "priceFcfa": 2500
}
```

The backend should:

1. Verify the user's Parent permission.
2. Validate the quantity and price.
3. Create the purchase record.
4. Mark the request as bought.
5. Complete these related database changes atomically.
6. Return the successful purchase response.

---

<a id="how-the-different-parts-communicate"></a>

# 17. 🔗 How the Different Parts Communicate

It is important for every team member to understand this process.

Imagine the frontend needs to display the household shopping list.

### Frontend

React Native sends an HTTP request:

```typescript
const response = await axios.get(`${API_URL}/households/${householdId}/list`, {
  headers: {
    Authorization: `Bearer ${token}`,
  },
});
```

### Backend

FastAPI receives the request.

It verifies the authentication token and household membership.

Then it retrieves the shopping-list information from MongoDB.

### Database

MongoDB returns the matching documents.

### Backend Response

FastAPI sends the data back as JSON.

### Frontend

React Native receives the JSON response and displays the shopping list.

This is how all the major features will work.

**Important:** The frontend should never connect directly to MongoDB. All database operations must go through the backend.

---

<a id="application-security"></a>

# 18. 🔒 Application Security

Security is important because the application contains private family information.

The following rules must be followed.

## Authentication

- Passwords must be hashed using Argon2id.
- Never store plain-text passwords.
- Use short-lived access tokens.
- Implement a controlled refresh-token strategy.
- Store mobile authentication credentials using secure device storage.

## Authorization

Every protected backend endpoint must verify the user's permissions.

For example, hiding the Mark as Bought button from a Child is not sufficient.

The backend must also reject a Child who tries to send a purchase request directly.

## Household Privacy

- Users must only access households they belong to.
- Users must not access another household's shopping list.
- Invitation codes should be difficult to guess.
- Invitation codes should support revocation and rotation.
- Joining attempts should be rate-limited.

## Database Security

- Never expose MongoDB credentials to the frontend.
- Never commit `.env` files.
- Validate user input.
- Avoid exposing private information unnecessarily.
- Use appropriate MongoDB database permissions.

## Production Security

- Use HTTPS.
- Configure trusted CORS origins.
- Keep secrets in environment variables or a secure hosting secret manager.
- Avoid logging passwords and authentication tokens.
- Define account deletion and household membership policies.

---

<a id="testing"></a>

# 19. 🧪 Testing the Application

Testing helps us identify problems before users start using the application.

We will test the backend, database and mobile application separately, then test them together.

## 19.1 Backend Testing

Use pytest.

Run:

```powershell
pytest
```

Test:

- User registration.
- Login with correct credentials.
- Login with incorrect credentials.
- Household creation.
- Household joining.
- Parent and Child permissions.
- Duplicate shopping requests.
- Purchase recording.
- Invalid prices.
- Invalid quantities.

## 19.2 API Testing

Use Postman or Hoppscotch.

Test each endpoint independently.

For example:

1. Register a user.
2. Log in.
3. Copy the authentication token.
4. Create a household.
5. Add an item.
6. Report the item as finished.
7. Retrieve the shopping list.
8. Mark the item as bought.
9. Retrieve purchase history.

## 19.3 Database Testing

Confirm that:

- Users are saved correctly.
- Duplicate memberships are prevented.
- Household information is isolated.
- Shopping requests are stored correctly.
- Report history is preserved.
- Purchase records are created correctly.

## 19.4 Frontend Testing

Test the following situations:

- Empty shopping list.
- Loading screens.
- Invalid form inputs.
- Network errors.
- Expired authentication tokens.
- Successful item reporting.
- Successful purchase recording.
- Different screen sizes.
- Navigation between screens.

## 19.5 Complete Application Testing

The most important test is the complete household shopping process.

1. Create a Parent account.
2. Create a household.
3. Generate an invitation code.
4. Create a Child account.
5. Join the household using the code.
6. Add household items.
7. Report rice as finished.
8. Confirm that the Parent sees rice on the shared list.
9. Mark rice as bought.
10. Enter the price.
11. Confirm that the purchase appears in history.

If this process works correctly, the application's main workflow is functioning.

---

<a id="development-roadmap"></a>

# 20. 🗓️ Development Roadmap

We should not try to build every feature at once.

The project will be developed in phases.

## Phase 1: Project Foundation

Tasks:

- Set up GitHub repository.
- Create frontend and backend folders.
- Install dependencies.
- Configure MongoDB.
- Connect FastAPI to MongoDB.
- Create the database collections and indexes.
- Implement registration and login.
- Implement household creation.
- Implement household joining.

**Completion condition:** Users can register, log in, create households and join households.

## Phase 2: Core Household Shopping

Tasks:

- Implement household item management.
- Implement Finished reporting.
- Implement Almost Finished reporting.
- Implement the shared shopping list.
- Implement duplicate report handling.
- Implement report history.
- Implement permanent items.

**Completion condition:** Family members can maintain one reliable shared shopping list.

## Phase 3: Shopping and Purchase History

Tasks:

- Create Shopping Mode.
- Allow Parents to mark items as bought.
- Record purchase prices.
- Record purchase quantities.
- Preserve unpurchased items.
- Implement purchase history.

**Completion condition:** A complete shopping trip can be recorded.

## Phase 4: Testing and Stabilization

Tasks:

- Test all backend endpoints.
- Test role permissions.
- Test duplicate handling.
- Test database operations.
- Fix errors.
- Improve loading and error states.
- Test on real Android phones.
- Prepare a stable Android release build.

**Completion condition:** The core application works reliably.

## Phase 5: Optional Enhancements

Only after the core application is stable should we implement:

- Real-time synchronization.
- Offline support.
- Automatic shopping forecasts.
- Budget estimates.
- WhatsApp and SMS sharing.

**Completion condition:** The optional features work without compromising the main shopping workflow.

---

<a id="deployment"></a>

# 21. 🚀 Deployment

Deployment means making the application available outside the developers' computers.

There are two major parts to deploy.

## 21.1 Backend Deployment

The FastAPI backend can be deployed using a hosting provider such as:

- Render: https://render.com/
- Railway: https://railway.com/

The deployed backend must have:

- Production environment variables.
- MongoDB connection string.
- Secure JWT secret.
- HTTPS.
- Error logging.
- Appropriate database permissions.

The final API address might look like:

```text
https://your-backend-domain.com/api/v1
```

The actual address will depend on the selected hosting provider.

## 21.2 Database Deployment

Use MongoDB Atlas or another suitable managed MongoDB hosting solution.

Configure:

- Production database.
- Database user permissions.
- Network access.
- Backups.
- Monitoring.

Development and production databases should be separate.

## 21.3 Mobile Application Deployment

For Android, Expo Application Services (EAS) can help build the application.

Documentation:

https://docs.expo.dev/build/introduction/

The team should prepare:

- Application name.
- Application icon.
- Splash screen.
- Android package identifier.
- Production API URL.
- App version.
- Release build.

The application can then be distributed through an appropriate Android distribution channel, including Google Play.

Before publishing, verify current Google Play requirements and testing policies.

---

<a id="common-problems-and-solutions"></a>

# 22. 🛠️ Common Problems and Solutions

## Problem 1: Python Is Not Recognized

Error:

```text
'python' is not recognized as an internal or external command
```

Solution:

- Confirm Python is installed.
- Check that Python was added to PATH.
- Restart PowerShell.
- Try:

```powershell
py --version
```

## Problem 2: Virtual Environment Cannot Activate

Error:

```text
running scripts is disabled on this system
```

Solution:

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then:

```powershell
.\venv\Scripts\Activate.ps1
```

## Problem 3: MongoDB Connection Failed

Possible causes:

- Incorrect connection string.
- Wrong database username or password.
- Internet connection problems.
- IP address not allowed in MongoDB Atlas.
- MongoDB service is not running locally.

Check the connection configuration and try again.

## Problem 4: Frontend Cannot Connect to Backend

Possible causes:

- Backend is not running.
- Incorrect API URL.
- Phone and computer are on different networks.
- Windows firewall is blocking the connection.
- Using `localhost` instead of the computer's LAN IP on a physical phone.

Verify the API address and restart the development servers if necessary.

## Problem 5: Expo Does Not Start

Try:

```powershell
npx expo start --clear
```

This clears the development cache and starts Expo again.

## Problem 6: Missing Python Package

If Python reports that a module cannot be found, make sure the virtual environment is activated.

Then run:

```powershell
pip install -r requirements.txt
```

---

<a id="important-development-rules"></a>

# 23. 📌 Important Development Rules

Every team member must follow these rules.

1. Do not put backend code inside the frontend folder.
2. Do not put frontend code inside the backend folder.
3. Never connect React Native directly to MongoDB.
4. All database communication must happen through FastAPI.
5. Always validate incoming data on the backend.
6. Always check household membership before accessing household information.
7. Always enforce Parent and Child permissions on the backend.
8. Never store plain-text passwords.
9. Never upload `.env` files to GitHub.
10. Use descriptive variable and function names.
11. Keep reusable frontend components in the components folder.
12. Keep API endpoints in separate router files.
13. Keep business logic in service files.
14. Write tests for important business rules.
15. Do not implement optional features before completing the main shopping workflow.
16. Use consistent naming conventions across the project.
17. Communicate with other team members before changing shared data structures or API contracts.
18. Preserve purchase history and report history.
19. Use database indexes and atomic operations to prevent duplicate requests.
20. Document important decisions so that every team member understands the implementation.

## Git and GitHub Collaboration

The team should use GitHub to manage the source code.

A simple workflow:

```bash
git clone YOUR_REPOSITORY_URL
```

Create a branch for your feature:

```bash
git checkout -b feature/authentication
```

Add changes:

```bash
git add .
```

Commit changes:

```bash
git commit -m "Implement user authentication"
```

Push your branch:

```bash
git push origin feature/authentication
```

Create a Pull Request on GitHub so another team member can review the code before it is merged.

Recommended branches:

- `main` – Stable project code.
- `develop` – Combined development work.
- `feature/authentication` – Authentication development.
- `feature/households` – Household management.
- `feature/shopping-list` – Shopping-list development.
- `feature/purchases` – Purchase functionality.

---

<a id="useful-learning-resources"></a>

# 24. 📚 Useful Learning Resources

The following official resources will help team members understand the technologies used in this project.

## Python

- Python documentation: https://docs.python.org/3/
- Python installation: https://www.python.org/downloads/

## FastAPI

- FastAPI documentation: https://fastapi.tiangolo.com/
- FastAPI tutorial: https://fastapi.tiangolo.com/tutorial/

## MongoDB

- MongoDB documentation: https://www.mongodb.com/docs/
- MongoDB Atlas: https://www.mongodb.com/products/platform/atlas-database
- PyMongo documentation: https://www.mongodb.com/docs/languages/python/pymongo-driver/current/

## React Native

- React Native documentation: https://reactnative.dev/docs/getting-started

## Expo

- Expo documentation: https://docs.expo.dev/
- Create an Expo project: https://docs.expo.dev/get-started/create-a-project/

## TypeScript

- TypeScript documentation: https://www.typescriptlang.org/docs/

## Git and GitHub

- Git documentation: https://git-scm.com/doc
- GitHub documentation: https://docs.github.com/

---

# ❤️ Final Note

Finished at Home is not simply a shopping-list application.

It is a platform designed to improve how families communicate, organize household supplies and manage their shopping responsibilities.

The most important thing is to make the application simple enough for anyone in a household to use, regardless of their technical knowledge.

A parent should not need technical knowledge to manage a shopping list.

A child should not need technical knowledge to report that milk has finished.

The application should make these activities straightforward.

**Our priority is to build a simple, reliable and useful application that solves a real problem for families.**

---

**Project:** Finished at Home
**Application Type:** Mobile Application
**Frontend:** React Native + Expo + TypeScript
**Backend:** Python + FastAPI
**Database:** MongoDB
**Database Driver:** PyMongo
**Initial Target:** Android
**Primary Currency:** FCFA
**Project Status:** Development

## Development workflow

### Branches

- `main` is the stable, production-ready branch.
- `dev` is the integration branch for completed development work.
- Create short-lived feature branches from `dev`, using `feature/<short-description>`.
- Fixes should use `fix/<short-description>` and documentation changes should use `docs/<short-description>`.

### Branch protection

Configure the following repository rules in GitHub (**Settings > Rules > Rulesets**):

- Protect `main` and `dev`.
- Require pull requests before merging; do not allow direct pushes.
- Require at least one approving review and dismiss stale approvals after new commits.
- Require status checks to pass before merging.
- Do not allow force pushes or branch deletion.
- Require conversation resolution before merging.
- Keep an up-to-date base branch policy enabled where available.

Merge feature branches into `dev` through pull requests. Merge `dev` into `main` through a pull request only after the test environment passes.

## Commit conventions

Use [Conventional Commits](https://www.conventionalcommits.org/) format:

```text
<type>(<scope>): <short description>

[optional body]
[optional footer]
```

Common types:

- `feat`: a new feature
- `fix`: a bug fix
- `docs`: documentation only
- `chore`: maintenance or tooling
- `test`: tests or test configuration
- `refactor`: code change that neither fixes a bug nor adds a feature
- `ci`: continuous integration configuration

Keep the description under 72 characters, use the imperative mood, and reference an issue in the footer when applicable (for example, `Refs: #123`).

## Environment configuration

Committed environment files contain non-secret development defaults:

- `config/development.env` for local development.
- `config/test.env` for the automated test environment.

Load the appropriate file without placing secrets in Git:

```text
FAM_ENV=development
```

Test configuration:

```text
FAM_ENV=test
```

Never commit real credentials, API keys, or production secrets. Add machine-specific secret files to `.gitignore` and provide placeholder/example values only.

## Testing

The Python test configuration is in `pyproject.toml`. With a virtual environment active, run:

```bash
python -m pip install pytest
python -m pytest
```
