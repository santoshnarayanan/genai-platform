# ------------------------------------------------
# Frontend Dockerfile
#
# Builds the React + Vite development container.
#
# Responsibilities:
# - Install Node dependencies
# - Run Vite dev server
# - Expose frontend on port 3000
#
# Used only for development environment.
# ------------------------------------------------

FROM node:20-alpine

WORKDIR /app

# Copy only package files first
COPY frontend/web-app/package*.json ./

# Install dependencies including optional ones (fix for rollup)
RUN npm install --include=optional

# Copy the rest of the code
COPY frontend/web-app .

EXPOSE 5173

CMD ["npm","run","dev","--","--host"]