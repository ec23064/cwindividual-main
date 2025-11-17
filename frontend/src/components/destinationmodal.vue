<template>
  <div class="modal show" style="display: block;" tabindex="-1">
    <div class="modal-dialog">
      <form @submit.prevent="save" class="modal-content">
        <div class="modal-header">
          <h5 class="modal-title">{{ isEdit ? "Edit Destination" : "Add Destination" }}</h5>
          <button type="button" class="btn-close" @click="$emit('close')"></button>
        </div>
        <div class="modal-body">
          <input v-model="localDestination.place" class="form-control mb-2" placeholder="Place" required />
          <textarea v-model="localDestination.details" class="form-control mb-2" placeholder="Details"></textarea>
          <input type="number" v-model.number="localDestination.length_of_stay" class="form-control mb-2" placeholder="Length of stay (days)" />
          <input type="date" v-model="localDestination.arrival_date" class="form-control mb-2" placeholder="Arrival date" />
          <div class="form-check">
            <input type="checkbox" id="visited" v-model="localDestination.is_visited" class="form-check-input" />
            <label for="visited" class="form-check-label">Visited</label>
          </div>
          <div v-if="error" class="text-danger mt-2">{{ error }}</div>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" @click="$emit('close')">Close</button>
          <button type="submit" class="btn btn-primary">{{ isEdit ? "Save Changes" : "Add Destination" }}</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
export default {
  props: {
    destination: { default: null },
    journeyId: { default: null }
  },
  data() {
    return {
      localDestination: this.destination ? { ...this.destination } : {
        place: "",
        details: "",
        length_of_stay: 0,
        arrival_date: "",
        is_visited: false,
        journey: this.journeyId
      },
      error: "",
    };
  },
  computed: {
    isEdit() {
      return this.destination !== null;
    },
  },
  methods: {
    async save() {
      const url = this.isEdit
        ? `http://localhost:8000/api/destinations/${this.localDestination.id}/`
        : "http://localhost:8000/api/destinations/";

      const method = this.isEdit ? "PUT" : "POST";

      try {
        const response = await fetch(url, {
          method: method,
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(this.localDestination),
        });

        if (!response.ok) {
          this.error = `Failed to ${this.isEdit ? "update" : "add"} destination.`;
          return;
        }
        this.$emit(this.isEdit ? "updated" : "saved");
        this.$emit("close");
      } catch (error) {
        this.error = "Network error, please try again.";
      }
    },
  },
};
</script>
