<script lang="ts">
  import { PUBLIC_API_BASE_URL } from '$app/env/public';

  let backendStatus = $state<'checking' | 'ready' | 'unavailable'>('checking');

  async function checkBackend() {
    try {
      const response = await fetch(`${PUBLIC_API_BASE_URL}/health/live`);
      backendStatus = response.ok ? 'ready' : 'unavailable';
    } catch {
      backendStatus = 'unavailable';
    }
  }

  $effect(() => {
    void checkBackend();
  });
</script>

<main>
  <section class="hero">
    <p class="eyebrow">Mission-ready knowledge platform</p>
    <h1>Space AI Assistant</h1>
    <p class="lede">
      A modular foundation for retrieval, agent workflows, and voice-assisted
      space-science research.
    </p>
    <div class="status" data-status={backendStatus}>
      Backend: {backendStatus}
    </div>
  </section>

  <section class="grid" aria-label="Platform capabilities">
    <article>
      <h2>Knowledge</h2>
      <p>Structured ingestion and evidence-backed retrieval.</p>
    </article>
    <article>
      <h2>Agents</h2>
      <p>Composable workflows with explicit tools and citations.</p>
    </article>
    <article>
      <h2>Voice</h2>
      <p>Accessible conversations with traceable responses.</p>
    </article>
  </section>
</main>

