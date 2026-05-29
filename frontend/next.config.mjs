/** @type {import('next').NextConfig} */
const nextConfig = {
    env: {
        NEXT_PUBLIC_API_URL: 'http://127.0.0.1:8000',
        NEXT_PUBLIC_BACKEND_URL: 'http://127.0.0.1:8000',
    },
};

export default nextConfig;