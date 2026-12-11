<template>
  <div>
    <h1>Home</h1>
    <div class="stats">
      <div class="panel stat" v-for="s in stats" :key="s.label"><div class="lbl">{{ s.label }}</div><div class="val">{{ s.value }}</div></div>
    </div>
    <div class="panel">
      <h3>Recent activity</h3>
      <ul class="activity">
        <li v-for="a in activity" :key="a"><span class="dot" aria-hidden="true"></span>{{ a }}</li>
      </ul>
    </div>
  </div>
</template>
<script setup>
const stats = [{ label: 'Open tasks', value: 42 }, { label: 'Due today', value: 7 }, { label: 'Completed this week', value: 19 }]
const activity = ['Maria closed "Fix login bug"', 'Sam created project "Q1 Launch"', 'Lee commented on "API docs"']
</script>
<style scoped>
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: var(--space-4); margin-bottom: var(--space-5); }
.stats .panel { margin-bottom: 0; }
.lbl { color: var(--color-text-muted); font-size: 13px; font-weight: 500; }
.val { font-size: 30px; font-weight: 600; letter-spacing: -0.02em; margin-top: var(--space-1); }
.activity { list-style: none; margin: 0; padding: 0; }
.activity li { display: flex; align-items: center; gap: var(--space-3); padding: var(--space-3) 0; border-bottom: 1px solid var(--color-border); color: var(--color-text); }
.activity li:last-child { border-bottom: none; padding-bottom: 0; }
.dot { width: 8px; height: 8px; border-radius: 50%; background: var(--color-primary); flex-shrink: 0; }
</style>
