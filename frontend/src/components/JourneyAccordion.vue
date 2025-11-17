<template>
  <div class="accordion" id="journeyAccordion">
    <div v-for="j in journeys" :key="j.id" class="accordion-item">
      <h2 class="accordion-header" :id="'heading' + j.id">
        <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse"
                :data-bs-target="'#collapse' + j.id" aria-expanded="false" :aria-controls="'collapse' + j.id">
          {{ j.name }} ({{ j.start_date }})
        </button>
      </h2>
      <div :id="'collapse' + j.id" class="accordion-collapse collapse" :aria-labelledby="'heading' + j.id"
           data-bs-parent="#journeyAccordion">
        <div class="accordion-body">
          <p>Description: {{ j.description }}</p>
          <p>Budget: £{{ j.budget }}</p>
          <p>
            Confirmed: 
            <span :class="{'text-success': j.is_confirmed, 'text-danger': !j.is_confirmed}">
              {{ j.is_confirmed ? "Yes" : "No" }}
            </span>
          </p>
          <button class="btn btn-info me-2" @click="$emit('edit-journey', j)">Edit</button>
          <button class="btn btn-danger" @click="$emit('delete-journey', j)">Delete</button>

          <hr />
          <h5>Destinations</h5>
          <DestinationList
            :destinations="destinations"
            :journeyId="j.id"
            @delete-destination="$emit('delete-destination', $event)"
            @edit-destination="$emit('edit-destination', $event)"
            @add-destination="$emit('add-destination', j.id)"
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import DestinationList from "./DestinationList.vue";

export default {
  props: ["journeys", "destinations"],
  components: { DestinationList },
};
</script>
