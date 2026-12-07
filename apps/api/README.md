## 🛠️ Run it locally

You need Docker Desktop, PHP 8.3+, Composer and Node.js.

**API** (Laravel + PostgreSQL + Mailpit via Sail)
```sh
cd apps/api
composer install
cp .env.example .env
./vendor/bin/sail up -d
./vendor/bin/sail artisan key:generate
./vendor/bin/sail artisan migrate
```
API: http://localhost · Mail inbox: http://localhost:8025 · Postgres from your machine: `localhost:5433`

**App** (Expo)
```sh
cd apps/mobile
npm install
npx expo start
```
Press `w` for the browser, or scan the QR code with Expo Go.