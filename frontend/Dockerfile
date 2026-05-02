# Build stage
FROM node:18-alpine AS build-stage

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

# Inject an empty API URL so the frontend issues requests relatively 
ENV VITE_API_URL=""

RUN npm run build

# Production stage
FROM nginx:alpine AS production-stage

# Copy custom Nginx proxy config
COPY nginx.conf /etc/nginx/conf.d/default.conf

# Copy built dist files
COPY --from=build-stage /app/dist /usr/share/nginx/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
