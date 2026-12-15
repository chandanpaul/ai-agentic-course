<script lang="ts">
  import { PUBLIC_API_BASE_URL } from '$app/env/public';

  type RagCitation = {
    id: string;
    title: string;
    source_url: string;
    section: string;
    excerpt: string;
  };

  type RagQueryResponse = {
    answer: string;
    citations: RagCitation[];
  };

  function isRagCitation(value: unknown): value is RagCitation {
    return (
      typeof value === 'object' &&
      value !== null &&
      'id' in value &&
      typeof value.id === 'string' &&
      'title' in value &&
      typeof value.title === 'string' &&
      'source_url' in value &&
      typeof value.source_url === 'string' &&
      'section' in value &&
      typeof value.section === 'string' &&
      'excerpt' in value &&
      typeof value.excerpt === 'string'
    );
  }

  function isRagQueryResponse(value: unknown): value is RagQueryResponse {
    return (
      typeof value === 'object' &&
      value !== null &&
      'answer' in value &&
      typeof value.answer === 'string' &&
      'citations' in value &&
      Array.isArray(value.citations) &&
      value.citations.every(isRagCitation)
    );
  }

  let backendStatus = $state<'checking' | 'ready' | 'unavailable'>('checking');
  let question = $state('');
  let answer = $state<RagQueryResponse | null>(null);
  let queryState = $state<'idle' | 'loading' | 'error'>('idle');
  let queryError = $state('');

  async function checkBackend() {
    try {
      const response = await fetch(`${PUBLIC_API_BASE_URL}/health/live`);
      backendStatus = response.ok ? 'ready' : 'unavailable';
    } catch {
      backendStatus = 'unavailable';
    }
  }

  async function askQuestion(event: SubmitEvent) {
    event.preventDefault();
    const submittedQuestion = question.trim();
    if (!submittedQuestion || queryState === 'loading') return;

    queryState = 'loading';
    queryError = '';
    answer = null;

    try {
      const response = await fetch(`${PUBLIC_API_BASE_URL}/api/v1/rag/query`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: submittedQuestion })
      });

      if (!response.ok) {
        throw new Error(`The query failed (${response.status}). Please try again.`);
      }

      const result: unknown = await response.json();
      if (!isRagQueryResponse(result)) {
        throw new Error('The API returned an unexpected response.');
      }

      answer = result;
      queryState = 'idle';
    } catch (error) {
      queryState = 'error';
      queryError =
        error instanceof Error ? error.message : 'The query could not be completed.';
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
    <div class="status" data-status={backendStatus} role="status" aria-live="polite">
      Backend: {backendStatus}
    </div>
  </section>

  <section class="rag-panel" aria-labelledby="rag-heading">
    <div class="rag-heading">
      <div>
        <p class="eyebrow">Try the sample knowledge base</p>
        <h2 id="rag-heading">Ask a space-science question</h2>
      </div>
      <p class="demo-note">Sample data · keyword retrieval · cited excerpts</p>
    </div>

    <form class="query-form" onsubmit={askQuestion}>
      <label for="rag-question">Your question</label>
      <textarea
        id="rag-question"
        bind:value={question}
        maxlength="500"
        placeholder="For example: What did Perseverance discover in Jezero Crater?"
        rows="3"
        required
      ></textarea>
      <div class="form-footer">
        <span>Try: Apollo 11, James Webb, Perseverance, Voyager, or the ISS.</span>
        <button type="submit" disabled={queryState === 'loading' || !question.trim()}>
          {queryState === 'loading' ? 'Searching…' : 'Ask'}
        </button>
      </div>
    </form>

    {#if queryState === 'error'}
      <p class="query-error" role="alert">{queryError}</p>
    {/if}

    {#if answer}
      <section class="answer" aria-labelledby="answer-heading" aria-live="polite">
        <h3 id="answer-heading">Answer from sample sources</h3>
        <p>{answer.answer}</p>
        {#if answer.citations.length > 0}
          <h4>Sources</h4>
          <ul class="citations">
            {#each answer.citations as citation (citation.id)}
              <li>
                <a href={citation.source_url} target="_blank" rel="noreferrer">
                  {citation.title}
                </a>
                <span>{citation.section}</span>
                <blockquote>{citation.excerpt}</blockquote>
              </li>
            {/each}
          </ul>
        {/if}
      </section>
    {/if}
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

