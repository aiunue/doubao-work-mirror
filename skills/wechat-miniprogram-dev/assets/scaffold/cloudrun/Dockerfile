FROM node:18-slim
WORKDIR /usr/src/app

# 北京时间（可选）
ENV TZ=Asia/Shanghai

COPY package*.json ./
RUN npm install --omit=dev --registry=https://registry.npmmirror.com
COPY . ./

EXPOSE 80
CMD ["node", "index.js"]
