# Multi-stage image
#   stage 1 (build): installs the locked dependencies, runs the tests, builds the pages and the server
#   stage 2 (run):   Node runs the built server, with the production dependencies only
#
#   docker build -t myapp .
#   docker run --rm -p 3000:3000 -v "$PWD/data:/data" myapp     # then open http://localhost:3000
#
# Settings (environment variables, with their defaults):
#   PORT=3000      the port the server listens on (0.0.0.0); the health check uses it too
#   DATA_DIR=/data the folder of the database — keep it: the course server keeps only /data
#   DB_FILE=<app>.db the database file inside DATA_DIR, named after the app: all the apps of one
#                  learner share the same /data folder on the course server

# ---------- stage 1: build ----------
FROM node:22-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund
COPY . .
RUN npm run test:run && npm run build

# ---------- stage 2: run ----------
FROM node:22-alpine
ARG SOURCE_COMMIT=unknown
ARG PORT=3000
LABEL org.opencontainers.image.revision="${SOURCE_COMMIT}"
ENV NODE_ENV=production \
    PORT=${PORT} \
    DATA_DIR=/data \
    DB_FILE=__APP_NAME__.db
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci --omit=dev --no-audit --no-fund && npm cache clean --force
COPY --from=build /app/dist ./dist
RUN mkdir -p "$DATA_DIR"
EXPOSE ${PORT}
# busybox wget is part of the alpine base image (no curl needed)
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
  CMD wget -q -O /dev/null "http://127.0.0.1:${PORT}/" || exit 1
CMD ["node", "dist/server/index.js"]
