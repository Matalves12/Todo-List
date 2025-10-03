<template>
  <div class="todo-container">
    <!-- Form de adicionar tarefa -->
    <form @submit.prevent="addTodo" class="todo-form">
      <input
        v-model="newTitle"
        placeholder="Nova tarefa..."
        class="todo-input"
      />
      <button type="submit" class="btn btn-add">Adicionar</button>
    </form>

    <!-- Lista de tarefas -->
    <ul class="todo-list">
      <li
        v-for="todo in todos"
        :key="todo.id"
        class="todo-item"
      >
        <input 
          type="checkbox" 
          :checked="todo.completed" 
          @change="toggle(todo)" 
        />

        <div class="todo-text" :class="{ completed: todo.completed }">
          <span v-if="editing !== todo.id">{{ todo.title }}</span>
          <input
            v-else
            v-model="editingTitle"
            class="edit-input"
            @keyup.enter="confirmEdit(todo)"
          />
        </div>

        <div class="actions">
          <button 
            v-if="editing !== todo.id" 
            class="btn btn-edit" 
            @click="startEdit(todo)"
          >
            ✏️ Editar
          </button>
          <button 
            v-else 
            class="btn btn-save" 
            @click="confirmEdit(todo)"
          >
            💾 Salvar
          </button>
          <button 
            class="btn btn-delete" 
            @click="remove(todo)"
          >
            🗑️ Excluir
          </button>
        </div>
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const API = import.meta.env.VITE_API_URL || 'http://localhost:5000/api'

const todos = ref([])
const newTitle = ref('')
const editing = ref(null)
const editingTitle = ref('')

async function load() {
  const res = await axios.get(`${API}/todos`)
  todos.value = res.data
}

onMounted(load)

async function addTodo() {
  if (!newTitle.value) return
  await axios.post(`${API}/todos`, { title: newTitle.value })
  newTitle.value = ''
  await load()
}

async function toggle(todo) {
  await axios.put(`${API}/todos/${todo.id}`, { completed: !todo.completed })
  await load()
}

function startEdit(todo) {
  editing.value = todo.id
  editingTitle.value = todo.title
}

async function confirmEdit(todo) {
  if (!editingTitle.value) return
  await axios.put(`${API}/todos/${todo.id}`, { title: editingTitle.value })
  editing.value = null
  editingTitle.value = ''
  await load()
}

async function remove(todo) {
  await axios.delete(`${API}/todos/${todo.id}`)
  await load()
}
</script>

<style scoped>
/* Container geral */
.todo-container {
  max-width: 500px;
  margin: 2rem auto;
  background: #fff;
  padding: 1.5rem;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.08);
  font-family: Arial, sans-serif;
}

/* Form de adicionar */
.todo-form {
  display: flex;
  gap: 10px;
}

.todo-input {
  flex: 1;
  padding: 10px;
  border-radius: 8px;
  border: 1px solid #ddd;
  font-size: 15px;
}

.btn {
  padding: 8px 12px;
  border-radius: 8px;
  cursor: pointer;
  border: none;
  font-size: 14px;
  transition: 0.2s;
}

.btn:hover {
  opacity: 0.85;
}

.btn-add {
  background: #4caf50;
  color: white;
  font-weight: bold;
}

.btn-edit {
  background: #2196f3;
  color: white;
}

.btn-save {
  background: #ff9800;
  color: white;
}

.btn-delete {
  background: #f44336;
  color: white;
}

/* Lista */
.todo-list {
  list-style: none;
  margin-top: 1.5rem;
  padding: 0;
}

.todo-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 8px;
  border-bottom: 1px solid #eee;
}

.todo-text {
  flex: 1;
  font-size: 15px;
}

.todo-text.completed {
  text-decoration: line-through;
  color: #999;
}

.edit-input {
  width: 100%;
  padding: 6px;
  border: 1px solid #ccc;
  border-radius: 6px;
}

.actions {
  display: flex;
  gap: 6px;
}
</style>
