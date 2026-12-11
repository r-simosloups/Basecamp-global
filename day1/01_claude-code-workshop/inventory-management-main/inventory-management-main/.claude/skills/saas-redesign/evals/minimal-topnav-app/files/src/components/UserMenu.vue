<template>
  <div class="user-menu">
    <button class="avatar" @click="open = !open">JD</button>
    <div v-if="open" class="dropdown">
      <a href="#" @click.prevent="emitAction('profile')">Profile</a>
      <a href="#" @click.prevent="emitAction('logout')">Log out</a>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
const open = ref(false)
const emitAction = (a) => { open.value = false; console.log('user action', a) }
</script>

<style scoped>
.user-menu { position: relative; }
.avatar { width: 36px; height: 36px; border-radius: 50%; border: none; background: #0b5fff; color: #fff; cursor: pointer; }
.dropdown { position: absolute; top: 100%; right: 0; margin-top: 6px; background: #fff; border: 1px solid #ddd; min-width: 140px; box-shadow: 0 2px 8px rgba(0,0,0,.1); }
.dropdown a { display: block; padding: 8px 12px; color: #222; text-decoration: none; }
.dropdown a:hover { background: #f3f3f3; }
</style>
