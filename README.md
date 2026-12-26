# Saturn Mind

Saturn Mind это Telegram бот, способный быстро и чётко решать школьные и другие учебные задачи по фото или тексту.

![saturn-mind](assets/logo.png)

---

## Краткое содержание
Многим школьникам и студентам порой приходится выполнять тяжёлые и непонятные задания в короткий срок, которые не всегда есть возможность сделать самостоятельно. Saturn Mind решает эту проблему: он использует Gemini API для обращения к мощной нейросети от Google, умеет обрабатывать фото от пользователя в высоком разрешении и имеет несколько режимов на любой случай, содержащие очень детальные промты для ИИ.

**Saturn Mind умеет:**
* Давать короткие ответы для тестов
* Писать детальное решение для задач или уравнений как в тетрадь
* Создавать сочинения и рассуждения на различные темы, при этом не слишком душно и заумно

![saturn-mind](assets/chat.png)

---

## Настройка

Перед этим обязательно создайте бота в @BotFather, сохраните его токен и отправьте команду /start, чтобы он вас увидел.

### Настройте файл среды: .env

```env
BOT_TOKEN=ВАШ_ТОКЕН_БОТА
GEMINI_API_KEYS=["AQ.zaSyExampleKey1", "AQ.zaSyExampleKey2"]
ALLOWED_USERS=[]
DEFAULT_MODEL=gemini-3.5-flash

# optional: cloudflare proxy worker
# TELEGRAM_BASE_URL={domain}
# GEMINI_BASE_URL={domain}
```


<details>
<summary>Пример кода для Cloudflare Worker (если нужен прокси)</summary>

```javascript
export default {
    async fetch(request, env) {
        if (request.method === 'OPTIONS') {
            return new Response(null, { status: 204 });
        }

        // secret header check
        if (env.PROXY_SECRET) {
            const secret = request.headers.get('X-Proxy-Secret');
            if (secret !== env.PROXY_SECRET) {
                return new Response('Forbidden', { status: 403 });
            }
        }

        const url = new URL(request.url);
        url.hostname = 'generativelanguage.googleapis.com';

        // cloudflare headers and secret clearing 
        const headers = new Headers(request.headers);
        headers.set('Host', 'generativelanguage.googleapis.com');
        headers.delete('X-Proxy-Secret');
        headers.delete('x-forwarded-for');
        headers.delete('x-real-ip');

        for (const key of [...headers.keys()]) {
            if (key.toLowerCase().startsWith('cf-')) {
                headers.delete(key);
            }
        }

        const newRequest = new Request(url.toString(), {
            method: request.method,
            headers,
            body: request.method === 'GET' || request.method === 'HEAD' ? null : request.body,
            redirect: 'follow',
        });

        return fetch(newRequest);
    },
};
```
</details>

## Установка

### Подключитесь на ваш сервер, перейдите в каталог, в который хотите разместить Saturn Mind, перенесите туда compose.yml и .env и пропишите:

```bash
mkdir -p data && chown -R 1001:1001 data
docker compose up -d
# или этот вариант если используете podman как и я
podman-compose up -d
```

---

## Лицензия
[MIT](LICENSE)