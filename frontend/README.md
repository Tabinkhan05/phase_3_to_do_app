# Frontend for Todo AI Chatbot

This directory contains the ChatKit-based frontend for the AI-powered Todo chatbot.

## Structure

- `src/` - Source code for the frontend application
- `public/` - Static assets and index.html
- `package.json` - Dependencies and scripts
- `tsconfig.json` - TypeScript configuration (if using TS)
- `vite.config.js` - Build configuration

## Tech Stack

- React with ChatUI Kit interface
- TypeScript for type safety
- Vite for bundling
- Axios for API calls

## Getting Started

1. Install dependencies:
   ```bash
   npm install
   ```

2. Create a `.env` file based on `.env.example`:
   ```bash
   cp .env.example .env
   ```
   
3. Update the environment variables in `.env` as needed

4. Start the development server:
   ```bash
   npm run dev
   ```

## Environment Variables

- `VITE_API_BASE_URL`: Base URL for the backend API (defaults to http://localhost:8000)
- `NEXT_PUBLIC_OPENAI_DOMAIN_KEY`: Domain key for OpenAI ChatKit (if using)

## Deployment

This frontend is ready for deployment to platforms like Vercel, Netlify, or GitHub Pages. Simply build the project:

```bash
npm run build
```

Then deploy the `dist/` folder to your hosting platform.