<template>
  <div class="modal show" style="display: block;" tabindex="-1">
    <div class="modal-dialog">
      <form @submit.prevent="save" class="modal-content">
        <div class="modal-header">
          <h5 class="modal-title">{{ isEdit ? "Edit Journey" : "Add Journey" }}</h5>
          <button type="button" class="btn-close" @click="$emit('close')"></button>
        </div>
        <div class="modal-body">
          <input v-model="localJourney.name" class="form-control mb-2" placeholder="Name" required />
          <textarea v-model="localJourney.description" class="form-control mb-2" placeholder="Description"></textarea>
          <input type="number" v-model.number="localJourney.budget" class="form-control mb-2" placeholder="Budget"/>
          <input type="date" v-model="localJourney.start_date" class="form-control mb-2" placeholder="Start Date"/>
          <div class="form-check">
            <input type="checkbox" id="confirmed" v-model="localJourney.is_confirmed" class="form-check-input" />
            <label for="confirmed" class="form-check-label">Confirmed</label>
          </div>
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" @click="$emit('close')">Close</button>
          <button type="submit" class="btn btn-primary">{{ isEdit ? "Save Changes" : "Add Journey" }}</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
export default {
  props: {
    journey: { default: null }
  },
  data() {
    return {
      localJourney: this.journey ? { ...this.journey } : {
        name: "",
        description: "",
        is_confirmed: false,
        budget: 0,
        start_date: "",
      },
    };
  },
  computed: {
    isEdit() {
      return this.journey !== null;
    }
  },
  methods: {
    async save() {
      const url = this.isEdit
        ? `http://10.6.52.48:8000/api/journeys/${this.localJourney.id}/`
        : "http://10.6.52.48:8000/api/journeys/";

      const method = this.isEdit ? "PUT" : "POST";

      const response = await fetch(url, {
        method: method,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(this.localJourney),
      });

      this.$emit(this.isEdit ? "updated" : "saved");
      this.$emit("close");
    }
  }
};
</script>
