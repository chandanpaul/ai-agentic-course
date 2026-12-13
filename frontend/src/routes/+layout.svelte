<script lang="ts">
  import '../app.css';
  let { children } = $props();
</script>

<svelte:head>
  <title>Space AI Assistant</title>
  <meta
    name="description"
    content="A modular knowledge assistant for space science and mission research."
  />
</svelte:head>

{@render children()}

