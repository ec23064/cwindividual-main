<template>
  <div class="modal show" style="display: block;" tabindex="-1">
    <div class="modal-dialog">
      <form @submit.prevent="saveJourney" class="modal-content">
        <div class="modal-header">
          <h5 class="modal-title">Add New Journey</h5>
          <button type="button" class="btn-close" @click="$emit('close')"></button>
        </div>
        <div class="modal-body">
          <input
            v-model="journey.name"
            class="form-control mb-2"
            placeholder="Name"
            required
          />
          <textarea
            v-model="journey.description"
            class="form-control mb-2"
            placeholder="Description"
          ></textarea>
          <input
            type="number"
            v-model.number="journey.budget"
            class="form-control mb-2"
            placeholder="Budget"
          />
          <input
            type="date"
            v-model="journey.start_date"
            class="form-control mb-2"
            placeholder="End Date"
          />
          <div class="form-check">
            <input
              type="checkbox"
              id="confirmed"
              v-model="journey.is_confirmed"
              class="form-check-input"
            />
            <label for="confirmed" class="form-check-label">Confirmed</label>
          </div>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" @click="$emit('close')">Close</button>
          <button type="submit" class="btn btn-primary">Save Journey</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      journey: {
        name: "",
        description: "",
        is_confirmed: false,
        budget: 0,
        start_date: "",
      },
    };
  },
  methods: {
    async saveJourney() {
      await fetch("http://localhost:8000/api/journeys/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(this.journey),
      });
      this.$emit("saved");
      this.$emit("close");
    },
  },
};
</script>
