# News Aggregator Frontend

Next.js 14 frontend for the News Aggregator platform.

## Setup

1. Install dependencies:
```bash
npm install
```

2. Create `.env.local` file:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

3. Run development server:
```bash
npm run dev
```

The app will be available at http://localhost:3000

## Features

- 📰 Article listing with pagination
- 🔍 Search functionality
- 🏷️ Category filtering
- 💾 Save articles (requires login)
- 🌙 Dark mode
- 📱 Fully responsive design
- 🔐 User authentication

## Project Structure

```
frontend/
├── app/              # Next.js app router pages
├── components/       # React components
├── contexts/         # React contexts
├── lib/             # Utilities and API client
└── types/           # TypeScript types
```

## Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint
- `npm run format` - Format code with Prettier

