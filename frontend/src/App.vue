<template>
  <div class="container pt-3">
    <div class="h1 text-center border rounded bg-light p-2 mb-3">Journey Planner</div>
    <JourneyAccordion
      :journeys="journeys"
      :destinations="destinations"
      @refresh="fetchAll"
      @delete-journey="deleteJourney"
      @edit-journey="openEditJourney"
      @add-destination="openAddDestination"
      @edit-destination="openEditDestination"
      @delete-destination="deleteDestination"
    />

    <button class="btn btn-primary mt-3" @click="showAddJourneyModal = true">Add Journey</button>

    <JourneyModal v-if="showAddJourneyModal" @close="showAddJourneyModal = false" @saved="fetchAll" />

    <JourneyEditModal v-if="showEditJourneyModal" :journey="journeyToEdit" @close="closeEditJourney" @updated="fetchAll" />

    <DestinationModal
      v-if="showAddDestinationModal"
      :journeyId="currentJourneyId"
      @close="closeDestinationModals"
      @saved="fetchAll"
    />
    <DestinationModal
      v-if="showEditDestinationModal"
      :destination="destinationToEdit"
      @close="closeDestinationModals"
      @updated="fetchAll"
    />
  </div>
</template>

<script>
import JourneyAccordion from "./components/JourneyAccordion.vue";
import JourneyModal from "./components/JourneyModal.vue";
import JourneyEditModal from "./components/JourneyEditModal.vue";
import DestinationModal from "./components/DestinationModal.vue";

export default {
  components: { JourneyAccordion, JourneyModal, JourneyEditModal, DestinationModal },
  data() {
    return {
      journeys: [],
      destinations: [],
      showAddJourneyModal: false,
      showEditJourneyModal: false,
      journeyToEdit: null,
      showAddDestinationModal: false,
      showEditDestinationModal: false,
      currentJourneyId: null,
      destinationToEdit: null,
    };
  },
  mounted() {
    this.fetchAll();
  },
  methods: {
    async fetchAll() {
      const journeyRes = await fetch("http://10.6.52.48:8000/api/journeys/");
      this.journeys = await journeyRes.json();
      const destRes = await fetch("http://10.6.52.48:8000/api/destinations/");
      this.destinations = await destRes.json();
    },
    async deleteJourney(journey) {
      if (confirm(`Delete journey: ${journey.name}?`)) {
        await fetch(`http://10.6.52.48:8000/api/journeys/${journey.id}/`, { method: "DELETE" });
        this.fetchAll();
      }
    },
    openEditJourney(journey) {
      this.journeyToEdit = { ...journey };
      this.showEditJourneyModal = true;
    },
    closeEditJourney() {
      this.showEditJourneyModal = false;
      this.journeyToEdit = null;
    },
    openAddDestination(journeyId) {
      this.currentJourneyId = journeyId;
      this.showAddDestinationModal = true;
    },
    openEditDestination(destination) {
      this.destinationToEdit = { ...destination };
      this.showEditDestinationModal = true;
    },
    closeDestinationModals() {
      this.showAddDestinationModal = false;
      this.showEditDestinationModal = false;
      this.destinationToEdit = null;
      this.currentJourneyId = null;
    },
    async deleteDestination(destination) {
      if (confirm(`Delete destination: ${destination.place}?`)) {
        await fetch(`http://10.6.52.48:8000/api/destinations/${destination.id}/`, { method: "DELETE" });
        this.fetchAll();
      }
    },
  },
};
</script>
