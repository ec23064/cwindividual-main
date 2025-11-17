<template>
  <div class="modal show" style="display: block;" tabindex="-1">
    <div class="modal-dialog">
      <form @submit.prevent="saveEdit" class="modal-content">
        <div class="modal-header">
          <h5 class="modal-title">Edit Journey</h5>
          <button type="button" class="btn-close" @click="$emit('close')"></button>
        </div>
        <div class="modal-body">
          <input v-model="localJourney.name" class="form-control mb-2" placeholder="Name" required />
          <textarea v-model="localJourney.description" class="form-control mb-2" placeholder="Description"></textarea>
          <input type="number" v-model.number="localJourney.budget" class="form-control mb-2" placeholder="Budget"/>
          <input type="date" v-model="localJourney.start_date" class="form-control mb-2" placeholder="End Date"/>
          <div class="form-check">
            <input type="checkbox" id="confirmed" v-model="localJourney.is_confirmed" class="form-check-input" />
            <label for="confirmed" class="form-check-label">Confirmed</label>
          </div>
          <div v-if="error" class="text-danger mt-2">{{ error }}</div>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" @click="$emit('close')">Close</button>
          <button type="submit" class="btn btn-primary">Save Changes</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
export default {
  props: ['journey'],
  data() {
    return {
      localJourney: { ...this.journey },
      error: ''
    };
  },
  methods: {
    async saveEdit() {
      try {
        const response = await fetch(`http://localhost:8000/api/journeys/${this.localJourney.id}/`, {
          method: "PUT",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(this.localJourney)
        });
        if (!response.ok) {
          this.error = "Failed to update journey.";
          return;
        }
        this.$emit("updated");
        this.$emit("close");
      } catch (err) {
        this.error = "Network error, please try again.";
      }
    }
  }
};
</script>
