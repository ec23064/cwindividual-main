<template>
  <div>
    <div v-for="dest in filteredDestinations" :key="dest.id" class="m-2 p-2 border rounded">
      <h6>{{ dest.place }} ({{ dest.arrival_date }})</h6>
      <p>{{ dest.details }}</p>
      <p>Length of stay: {{ dest.length_of_stay }} day{{ dest.length_of_stay === 1 ? '' : 's' }}</p>
      <p>
        Visited: 
        <span :class="{'text-success': dest.is_visited, 'text-danger': !dest.is_visited}">
          {{ dest.is_visited ? "Yes" : "No" }}
        </span>
      </p>
      <button class="btn btn-info btn-sm me-2" @click="$emit('edit-destination', dest)">Edit</button>
      <button class="btn btn-danger btn-sm" @click="$emit('delete-destination', dest)">Delete</button>
    </div>
    <button class="btn btn-primary btn-sm mt-2" @click="$emit('add-destination')">Add Destination</button>
  </div>
</template>

<script>
export default {
  props: ["destinations", "journeyId"],
  computed: {
    filteredDestinations() {
      return this.destinations.filter((d) => d.journey === this.journeyId);
    },
  },
};
</script>
