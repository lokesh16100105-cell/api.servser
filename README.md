# REXX MEN'S WEAR – SMTP Email & Verification Backend

Node.js + Express.js + MySQL + Nodemailer SMTP email notification and OTP verification backend for **REXX MEN'S WEAR** (Sky Blue + White theme).

## Architecture

- `backend/config/emailConfig.js`: Centralized Nodemailer Gmail SMTP (`smtp.gmail.com:587`, `secure: false`, STARTTLS) configuration driven by environment variables.
- `backend/config/db.js`: MySQL connection pool (`mysql2/promise`).
- `backend/database/schema.sql`: Database schema (`customers`, `email_verifications`, `password_resets`, `email_logs`).
- `backend/services/emailService.js`: Centralized template rendering (HTML-escaped) and 7 automated email workflows.
- `backend/services/otpService.js`: 6-digit CSPRNG OTP generation, HMAC-SHA256 hashing, 5-minute expiry, 5-attempt limit, 60-second resend cooldown, and invalidation of prior OTPs.
- `backend/templates/`: Sky Blue + White responsive HTML templates (`welcomeEmail.html`, `otpEmail.html`, `orderConfirmation.html`, `paymentSuccess.html`, `orderStatus.html`, `passwordReset.html`, `adminNotification.html`).
- `backend/controllers/` & `backend/routes/`: Auth/OTP routes (`/api/auth/*`) and Email notification routes (`/api/email/*`).
- `backend/middleware/`: JWT authentication, verified-email gating, admin/internal API key checks, and rate limiting.
- `backend/utils/emailValidator.js`: Email syntax validation, CRLF header-injection protection, disposable domain checks, and HTML/URL sanitization.

## Quick Setup

1. **Install dependencies**
   ```powershell
   cd backend
   npm install
   ```
2. **Initialize MySQL database**
   Run `backend/database/schema.sql` against your MySQL instance.
3. **Configure environment**
   Update `backend/.env` (never commit `.env` to Git):
   - Set `DB_HOST`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`
   - Set `SMTP_USER` and a 16-character Gmail App Password in `SMTP_PASS`
   - Set strong random values for `JWT_SECRET`, `OTP_HASH_SECRET`, and `INTERNAL_API_KEY`
4. **Run tests & start server**
   ```powershell
   npm test
   npm start
   ```
