import { defineEnvVars } from '@sveltejs/kit/env';

export const variables = defineEnvVars({
  PUBLIC_API_BASE_URL: {
    public: true,
    static: false,
    schema: (value) => value ?? 'http://localhost:8000'
  }
});
