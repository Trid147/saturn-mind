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
