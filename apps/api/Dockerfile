FROM node:20-alpine
WORKDIR /app
COPY package.json ./
COPY prisma ./prisma
RUN npm install
COPY tsconfig.json ./
COPY src ./src
RUN npx prisma generate && npm run build
ENV PORT=4318
EXPOSE 4318
CMD ["sh","-c","npx prisma db push && npm run db:seed && node dist/src/server.js"]