# Deployment Guide

This guide explains how to deploy the Employee Evaluation application for free.

## 1. Backend (Render)
We will deploy the Node.js/Express backend to Render.

1.  **Sign Up**: Go to [render.com](https://render.com) and sign up with GitHub.
2.  **New Web Service**: Click "New +" -> "Web Service".
3.  **Connect Repo**: Select your `employee-evaluation` repository.
4.  **Configure**:
    *   **Name**: `employee-evaluation-api` (or similar)
    *   **Region**: Choose one close to you.
    *   **Branch**: `main`
    *   **Root Directory**: `.` (leave empty)
    *   **Runtime**: `Node`
    *   **Build Command**: `npm install`
    *   **Start Command**: `npm start`
    *   **Plan**: Free
5.  **Environment Variables**:
    *   Scroll down to "Environment Variables".
    *   Add `MONGO_URI`: Your MongoDB Connection String (e.g., `mongodb+srv://<user>:<pass>@cluster0.mongodb.net/employee-evaluation`).
    *   *Note: If you skip this, the app will run with an in-memory DB that resets on every restart.*
6.  **Deploy**: Click "Create Web Service".
7.  **Copy URL**: Once deployed, copy the service URL (e.g., `https://employee-evaluation-api.onrender.com`).

## 2. Frontend (Vercel)
We will deploy the React/Vite frontend to Vercel.

1.  **Sign Up**: Go to [vercel.com](https://vercel.com) and sign up with GitHub.
2.  **Add New Project**: Click "Add New..." -> "Project".
3.  **Import Repo**: Import your `employee-evaluation` repository.
4.  **Configure**:
    *   **Framework Preset**: Vite (should be auto-detected).
    *   **Root Directory**: `.` (leave empty).
5.  **Environment Variables**:
    *   Expand "Environment Variables".
    *   Add `VITE_API_URL`: The Render URL you copied in Step 1 (e.g., `https://employee-evaluation-api.onrender.com/api`).
    *   *Important: Add `/api` to the end of the URL.*
6.  **Deploy**: Click "Deploy".

## 3. Final Verification
1.  Open your Vercel URL.
2.  Try to log in with `admin` / `admin`.
3.  If successful, your full-stack app is live!
